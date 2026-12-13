# AuxiliaryRocketLauncherComponent runtime API

- Module: AuxiliaryRocketLauncherComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:14Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### AuxiliaryRocketLauncherComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AuxiliaryRocketLauncherAmmoState", 
    "AuxiliaryRocketLauncherComponent", 
    "AuxiliaryRocketLauncherState", 
    "IGunMechanicComponent", 
    "IMechanicCommandsComponent", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "SECONDARY_GUN_STATE", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createAuxiliaryRocketLauncherInput", 
    "createAuxiliaryRocketLauncherStatesEvents", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "division", 
    "eventHandler", 
    "ifPlayerVehicle", 
    "typing"
  ]
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherAmmoState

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

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherAmmoState"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_ACTIVATE_INPUT_ACTION_NAME", 
    "_ACTIVATE_INPUT_PROFILE_NAME", 
    "_AuxiliaryRocketLauncherComponent__switchAimingMode", 
    "_AuxiliaryRocketLauncherComponent__tryActivate", 
    "_SWITCH_MODE_INPUT_ACTION_NAME", 
    "_SWITCH_MODE_INPUT_PROFILE_NAME", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "commandsEvents", 
    "getGunInstallationIndex", 
    "getMechanicState", 
    "isInAimingMode", 
    "onCollectAmmoStates", 
    "onDestroy", 
    "set_status", 
    "set_visualStatus", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._AuxiliaryRocketLauncherComponent__switchAimingMode

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._AuxiliaryRocketLauncherComponent__tryActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.getGunInstallationIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.isInAimingMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.set_status

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.set_visualStatus

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "isTransition", 
    "isValidForAimingMode", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState.isValidForAimingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState"
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState"
}

### AuxiliaryRocketLauncherComponent.IGunMechanicComponent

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

### AuxiliaryRocketLauncherComponent.IMechanicCommandsComponent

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

### AuxiliaryRocketLauncherComponent.IMechanicCommandsComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AuxiliaryRocketLauncherComponent.IMechanicCommandsComponent"
}

### AuxiliaryRocketLauncherComponent.IMechanicStatesComponent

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

### AuxiliaryRocketLauncherComponent.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.IMechanicStatesComponent"
}

### AuxiliaryRocketLauncherComponent.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AuxiliaryRocketLauncherComponent.IMechanicStatesComponent"
}

### AuxiliaryRocketLauncherComponent.ReprInjector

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

### AuxiliaryRocketLauncherComponent.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.ReprInjector"
}

### AuxiliaryRocketLauncherComponent.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.ReprInjector"
}

### AuxiliaryRocketLauncherComponent.SECONDARY_GUN_STATE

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

### AuxiliaryRocketLauncherComponent.SECONDARY_GUN_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.SECONDARY_GUN_STATE"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent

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

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent"
}

### AuxiliaryRocketLauncherComponent.VehicleMechanicCommand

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

### AuxiliaryRocketLauncherComponent.VehicleMechanicKey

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

### AuxiliaryRocketLauncherComponent.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleMechanicKey"
}

### AuxiliaryRocketLauncherComponent.VehicleMechanicKeys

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

### AuxiliaryRocketLauncherComponent.createAuxiliaryRocketLauncherInput

- Kind: function
- Signature: (component, switchModeProfileName, switchModeActionName, activateProfileName, activateActionName, switchModeCallback, activateCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AuxiliaryRocketLauncherComponent.createAuxiliaryRocketLauncherStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AuxiliaryRocketLauncherComponent.createMechanicCommandsEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AuxiliaryRocketLauncherComponent.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AuxiliaryRocketLauncherComponent.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AuxiliaryRocketLauncherComponent.ifPlayerVehicle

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

- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherAmmoState — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherAmmoState.getAmmoMode (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._AuxiliaryRocketLauncherComponent__switchAimingMode (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._AuxiliaryRocketLauncherComponent__tryActivate (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._onAppearanceReady (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._onAvatarReady (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._onComponentAvatarUpdate (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.getGunInstallationIndex (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.getMechanicState (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.onCollectAmmoStates (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.onDestroy (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.set_status (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.set_visualStatus (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — DECLARES_PROPERTY → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.commandsEvents (Runtime property descriptor)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — DECLARES_PROPERTY → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.isInAimingMode (Runtime property descriptor)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — DECLARES_PROPERTY → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.statesEvents (Runtime property descriptor)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — DECLARES_PROPERTY → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.vehicleMechanicKey (Runtime property descriptor)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — INHERITS → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState.isTransition (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState.isValidForAimingMode (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState — DECLARES_PROPERTY → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState.progress (Runtime property descriptor)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState — DECLARES_PROPERTY → AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState.timeLeft (Runtime property descriptor)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState — INHERITS → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.IGunMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.IGunMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.IMechanicCommandsComponent — DECLARES_PROPERTY → AuxiliaryRocketLauncherComponent.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- AuxiliaryRocketLauncherComponent.IMechanicCommandsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.IMechanicStatesComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.IMechanicStatesComponent — DECLARES_PROPERTY → AuxiliaryRocketLauncherComponent.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- AuxiliaryRocketLauncherComponent.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.ReprInjector — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.ReprInjector.simple (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.ReprInjector — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.ReprInjector.withParent (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.SECONDARY_GUN_STATE — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.SECONDARY_GUN_STATE.toString (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_METHOD → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — DECLARES_PROPERTY → AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.VehicleMechanicCommand — INHERITS → enum.Enum (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent.VehicleMechanicKey — DECLARES_PROPERTY → AuxiliaryRocketLauncherComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- AuxiliaryRocketLauncherComponent.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- AuxiliaryRocketLauncherComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:32Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 76 relationships.
