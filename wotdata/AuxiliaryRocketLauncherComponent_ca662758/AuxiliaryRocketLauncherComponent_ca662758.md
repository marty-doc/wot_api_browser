# AuxiliaryRocketLauncherComponent runtime API

- Module: AuxiliaryRocketLauncherComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:41Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### AuxiliaryRocketLauncherComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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
  "attribute_count": 1, 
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
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/mechanic_models.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._AuxiliaryRocketLauncherComponent__tryActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AuxiliaryRocketLauncherComponent.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AuxiliaryRocketLauncherComponent.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AuxiliaryRocketLauncherComponent.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AuxiliaryRocketLauncherComponent.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AuxiliaryRocketLauncherComponent.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AuxiliaryRocketLauncherComponent.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AuxiliaryRocketLauncherComponent.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStates"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AuxiliaryRocketLauncherComponent.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AuxiliaryRocketLauncherComponent.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.set_status

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AuxiliaryRocketLauncherComponent.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent.set_visualStatus

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AuxiliaryRocketLauncherComponent.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 4, 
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
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/mechanic_models.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState.isValidForAimingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.AuxiliaryRocketLauncherState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/mechanic_models.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 0, 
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
  "attribute_count": 1, 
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
  "attribute_count": 2, 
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
  "owner_class": "AuxiliaryRocketLauncherComponent.IMechanicStatesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 2, 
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
  "owner_class": "AuxiliaryRocketLauncherComponent.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.SECONDARY_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "AuxiliaryRocketLauncherComponent.SECONDARY_GUN_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5936, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AuxiliaryRocketLauncherComponent.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AuxiliaryRocketLauncherComponent.VehicleMechanicCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "attribute_count": 1, 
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
  "attribute_count": 45, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "component", 
      "switchModeProfileName", 
      "switchModeActionName", 
      "activateProfileName", 
      "activateActionName", 
      "switchModeCallback", 
      "activateCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_inputs/__init__.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.createAuxiliaryRocketLauncherStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AuxiliaryRocketLauncherComponent.createMechanicCommandsEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AuxiliaryRocketLauncherComponent.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_prefabs.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/events_handler.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AuxiliaryRocketLauncherComponent.ifPlayerVehicle

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "method"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T11:47:41Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 76 relationships.
