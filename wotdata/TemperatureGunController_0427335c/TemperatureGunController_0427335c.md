# TemperatureGunController runtime API

- Module: TemperatureGunController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:36Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### TemperatureGunController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "DEFAULT_TEMPERATURE_COMPONENT_PARAMS", 
    "DEFAULT_TEMPERATURE_MECHANIC_STATE", 
    "IGunMechanicComponent", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "TemperatureGunAmmoState", 
    "TemperatureGunComponentParams", 
    "TemperatureGunController", 
    "TemperatureGunMechanicState", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createTemperatureStatesEvents", 
    "eventHandler", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

### TemperatureGunController.DEFAULT_TEMPERATURE_COMPONENT_PARAMS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_TemperatureGunComponentParams__coolingDelay", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_TemperatureComponentParams__maxTemperature", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_TemperatureComponentParams__coolingPerSec", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams"
}

### TemperatureGunController.DEFAULT_TEMPERATURE_MECHANIC_STATE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_isStaticTemperature", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_temperature", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_updateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_directionFactor", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_coolingSpeed", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_thermalStateID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_state", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_params", 
      "type": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState"
}

### TemperatureGunController.IGunMechanicComponent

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

### TemperatureGunController.IMechanicStatesComponent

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

### TemperatureGunController.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.IMechanicStatesComponent", 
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

### TemperatureGunController.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TemperatureGunController.IMechanicStatesComponent"
}

### TemperatureGunController.ReprInjector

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

### TemperatureGunController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.ReprInjector", 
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

### TemperatureGunController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.ReprInjector", 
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

### TemperatureGunController.TemperatureGunAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mechanicState"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### TemperatureGunController.TemperatureGunAmmoState.mechanicState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TemperatureGunController.TemperatureGunAmmoState"
}

### TemperatureGunController.TemperatureGunComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "coolingDelay", 
    "fromMechanicParams"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams", 
    "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic"
  ]
}

### TemperatureGunController.TemperatureGunComponentParams.coolingDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TemperatureGunController.TemperatureGunComponentParams"
}

### TemperatureGunController.TemperatureGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.TemperatureGunComponentParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/temperature_gun/mechanic_models.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TemperatureGunController.TemperatureGunController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_TemperatureGunController__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onCollectAmmoStates", 
    "onDestroy", 
    "set_stateStatus", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### TemperatureGunController.TemperatureGunController._TemperatureGunController__updateMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.TemperatureGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TemperatureGunController.TemperatureGunController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.TemperatureGunController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TemperatureGunController.TemperatureGunController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.TemperatureGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TemperatureGunController.TemperatureGunController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.TemperatureGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### TemperatureGunController.TemperatureGunController._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.TemperatureGunController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TemperatureGunController.TemperatureGunController.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.TemperatureGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TemperatureGunController.TemperatureGunController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.TemperatureGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TemperatureGunController.TemperatureGunController.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.TemperatureGunController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStates"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TemperatureGunController.TemperatureGunController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.TemperatureGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TemperatureGunController.TemperatureGunController.set_stateStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.TemperatureGunController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TemperatureGunController.TemperatureGunController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TemperatureGunController.TemperatureGunController"
}

### TemperatureGunController.TemperatureGunController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TemperatureGunController.TemperatureGunController"
}

### TemperatureGunController.TemperatureGunMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fromComponentStatus", 
    "getCoolingTime"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState", 
    "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic"
  ]
}

### TemperatureGunController.TemperatureGunMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, status, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.TemperatureGunMechanicState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "params"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/temperature_gun/mechanic_models.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TemperatureGunController.TemperatureGunMechanicState.getCoolingTime

- Kind: method
- Signature: (self, targetTemperature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.TemperatureGunMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetTemperature"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/temperature_gun/mechanic_models.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TemperatureGunController.VehicleDynamicComponent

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

### TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

### TemperatureGunController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent", 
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

### TemperatureGunController.VehicleMechanicKey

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

### TemperatureGunController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TemperatureGunController.VehicleMechanicKey"
}

### TemperatureGunController.VehicleMechanicKeys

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

### TemperatureGunController.createTemperatureStatesEvents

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

### TemperatureGunController.eventHandler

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

### TemperatureGunController.getVehicleDescrMechanicParams

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescriptor", 
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 81, 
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

- TemperatureGunController.IGunMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- TemperatureGunController.IGunMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- TemperatureGunController.IMechanicStatesComponent — DECLARES_METHOD → TemperatureGunController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- TemperatureGunController.IMechanicStatesComponent — DECLARES_PROPERTY → TemperatureGunController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- TemperatureGunController.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- TemperatureGunController.ReprInjector — DECLARES_METHOD → TemperatureGunController.ReprInjector.simple (Runtime class dictionary)
- TemperatureGunController.ReprInjector — DECLARES_METHOD → TemperatureGunController.ReprInjector.withParent (Runtime class dictionary)
- TemperatureGunController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- TemperatureGunController.TemperatureGunAmmoState — DECLARES_PROPERTY → TemperatureGunController.TemperatureGunAmmoState.mechanicState (Runtime property descriptor)
- TemperatureGunController.TemperatureGunAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- TemperatureGunController.TemperatureGunComponentParams — DECLARES_METHOD → TemperatureGunController.TemperatureGunComponentParams.fromMechanicParams (Runtime class dictionary)
- TemperatureGunController.TemperatureGunComponentParams — DECLARES_PROPERTY → TemperatureGunController.TemperatureGunComponentParams.coolingDelay (Runtime property descriptor)
- TemperatureGunController.TemperatureGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams (Runtime class __bases__)
- TemperatureGunController.TemperatureGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic (Runtime class __bases__)
- TemperatureGunController.TemperatureGunController — DECLARES_METHOD → TemperatureGunController.TemperatureGunController._TemperatureGunController__updateMechanicState (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController — DECLARES_METHOD → TemperatureGunController.TemperatureGunController._collectComponentParams (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController — DECLARES_METHOD → TemperatureGunController.TemperatureGunController._onAppearanceReady (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController — DECLARES_METHOD → TemperatureGunController.TemperatureGunController._onComponentAppearanceUpdate (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController — DECLARES_METHOD → TemperatureGunController.TemperatureGunController._onComponentAvatarUpdate (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController — DECLARES_METHOD → TemperatureGunController.TemperatureGunController.getComponentParams (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController — DECLARES_METHOD → TemperatureGunController.TemperatureGunController.getMechanicState (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController — DECLARES_METHOD → TemperatureGunController.TemperatureGunController.onCollectAmmoStates (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController — DECLARES_METHOD → TemperatureGunController.TemperatureGunController.onDestroy (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController — DECLARES_METHOD → TemperatureGunController.TemperatureGunController.set_stateStatus (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController — DECLARES_PROPERTY → TemperatureGunController.TemperatureGunController.statesEvents (Runtime property descriptor)
- TemperatureGunController.TemperatureGunController — DECLARES_PROPERTY → TemperatureGunController.TemperatureGunController.vehicleMechanicKey (Runtime property descriptor)
- TemperatureGunController.TemperatureGunController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- TemperatureGunController.TemperatureGunController — INHERITS → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- TemperatureGunController.TemperatureGunController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- TemperatureGunController.TemperatureGunMechanicState — DECLARES_METHOD → TemperatureGunController.TemperatureGunMechanicState.fromComponentStatus (Runtime class dictionary)
- TemperatureGunController.TemperatureGunMechanicState — DECLARES_METHOD → TemperatureGunController.TemperatureGunMechanicState.getCoolingTime (Runtime class dictionary)
- TemperatureGunController.TemperatureGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState (Runtime class __bases__)
- TemperatureGunController.TemperatureGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic (Runtime class __bases__)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_METHOD → TemperatureGunController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent — DECLARES_PROPERTY → TemperatureGunController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- TemperatureGunController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TemperatureGunController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- TemperatureGunController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- TemperatureGunController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- TemperatureGunController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- TemperatureGunController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- TemperatureGunController.VehicleMechanicKey — DECLARES_PROPERTY → TemperatureGunController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- TemperatureGunController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- TemperatureGunController — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams (Instance found in module global namespace)
- TemperatureGunController — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState (Instance found in module global namespace)
- TemperatureGunController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:36Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 71 relationships.
