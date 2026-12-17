# HeatingZonesGunComponent runtime API

- Module: HeatingZonesGunComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:08Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### HeatingZonesGunComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "DEFAULT_HEATING_ZONES_COMPONENT_PARAMS", 
    "DEFAULT_HEATING_ZONES_MECHANIC_STATE", 
    "HeatingZonesGunComponent", 
    "HeatingZonesGunComponentParams", 
    "HeatingZonesGunMechanicState", 
    "IGunMechanicComponent", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

### HeatingZonesGunComponent.DEFAULT_HEATING_ZONES_COMPONENT_PARAMS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_HeatingZonesGunComponentParams__mediumZonePercent", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_HeatingZonesGunComponentParams__lowZonePercent", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams"
}

### HeatingZonesGunComponent.DEFAULT_HEATING_ZONES_MECHANIC_STATE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_HeatingZonesGunMechanicState__heatingZoneState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_HeatingZonesGunMechanicState__params", 
      "type": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState"
}

### HeatingZonesGunComponent.HeatingZonesGunComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_HeatingZonesGunComponent__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onDestroy", 
    "set_state", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### HeatingZonesGunComponent.HeatingZonesGunComponent._HeatingZonesGunComponent__updateMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeatingZonesGunComponent.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HeatingZonesGunComponent.HeatingZonesGunComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeatingZonesGunComponent.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HeatingZonesGunComponent.HeatingZonesGunComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeatingZonesGunComponent.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HeatingZonesGunComponent.HeatingZonesGunComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/HeatingZonesGunComponent.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### HeatingZonesGunComponent.HeatingZonesGunComponent.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeatingZonesGunComponent.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HeatingZonesGunComponent.HeatingZonesGunComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeatingZonesGunComponent.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HeatingZonesGunComponent.HeatingZonesGunComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeatingZonesGunComponent.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HeatingZonesGunComponent.HeatingZonesGunComponent.set_state

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent", 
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
    "filename": "scripts/client/HeatingZonesGunComponent.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HeatingZonesGunComponent.HeatingZonesGunComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent"
}

### HeatingZonesGunComponent.HeatingZonesGunComponent.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent"
}

### HeatingZonesGunComponent.HeatingZonesGunComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "fromMechanicParams", 
    "lowZonePercent", 
    "mediumZonePercent"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams"
  ]
}

### HeatingZonesGunComponent.HeatingZonesGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponentParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/heating_zones_gun/mechanic_models.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HeatingZonesGunComponent.HeatingZonesGunComponentParams.lowZonePercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponentParams"
}

### HeatingZonesGunComponent.HeatingZonesGunComponentParams.mediumZonePercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponentParams"
}

### HeatingZonesGunComponent.HeatingZonesGunMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fromComponentStatus", 
    "heatingZoneState", 
    "isComfortZone", 
    "isTransition"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState"
  ]
}

### HeatingZonesGunComponent.HeatingZonesGunMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, heatingZoneState, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunMechanicState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "heatingZoneState", 
      "params"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/heating_zones_gun/mechanic_models.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HeatingZonesGunComponent.HeatingZonesGunMechanicState.heatingZoneState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunMechanicState"
}

### HeatingZonesGunComponent.HeatingZonesGunMechanicState.isComfortZone

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunMechanicState"
}

### HeatingZonesGunComponent.HeatingZonesGunMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/heating_zones_gun/mechanic_models.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HeatingZonesGunComponent.IGunMechanicComponent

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

### HeatingZonesGunComponent.IMechanicStatesComponent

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

### HeatingZonesGunComponent.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.IMechanicStatesComponent", 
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

### HeatingZonesGunComponent.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.IMechanicStatesComponent"
}

### HeatingZonesGunComponent.ReprInjector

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

### HeatingZonesGunComponent.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.ReprInjector", 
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

### HeatingZonesGunComponent.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.ReprInjector", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent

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

### HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

### HeatingZonesGunComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent", 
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

### HeatingZonesGunComponent.VehicleMechanicKey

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

### HeatingZonesGunComponent.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.VehicleMechanicKey"
}

### HeatingZonesGunComponent.VehicleMechanicKeys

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

### HeatingZonesGunComponent.createMechanicPrefabSpawner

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

### HeatingZonesGunComponent.createMechanicStatesEvents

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

### HeatingZonesGunComponent.getVehicleDescrMechanicParams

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

- HeatingZonesGunComponent.HeatingZonesGunComponentParams — DECLARES_METHOD → HeatingZonesGunComponent.HeatingZonesGunComponentParams.fromMechanicParams (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponentParams — DECLARES_PROPERTY → HeatingZonesGunComponent.HeatingZonesGunComponentParams.lowZonePercent (Runtime property descriptor)
- HeatingZonesGunComponent.HeatingZonesGunComponentParams — DECLARES_PROPERTY → HeatingZonesGunComponent.HeatingZonesGunComponentParams.mediumZonePercent (Runtime property descriptor)
- HeatingZonesGunComponent.HeatingZonesGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams (Runtime class __bases__)
- HeatingZonesGunComponent.HeatingZonesGunComponent — DECLARES_METHOD → HeatingZonesGunComponent.HeatingZonesGunComponent._HeatingZonesGunComponent__updateMechanicState (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponent — DECLARES_METHOD → HeatingZonesGunComponent.HeatingZonesGunComponent._collectComponentParams (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponent — DECLARES_METHOD → HeatingZonesGunComponent.HeatingZonesGunComponent._onAppearanceReady (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponent — DECLARES_METHOD → HeatingZonesGunComponent.HeatingZonesGunComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponent — DECLARES_METHOD → HeatingZonesGunComponent.HeatingZonesGunComponent.getComponentParams (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponent — DECLARES_METHOD → HeatingZonesGunComponent.HeatingZonesGunComponent.getMechanicState (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponent — DECLARES_METHOD → HeatingZonesGunComponent.HeatingZonesGunComponent.onDestroy (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponent — DECLARES_METHOD → HeatingZonesGunComponent.HeatingZonesGunComponent.set_state (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponent — DECLARES_PROPERTY → HeatingZonesGunComponent.HeatingZonesGunComponent.statesEvents (Runtime property descriptor)
- HeatingZonesGunComponent.HeatingZonesGunComponent — DECLARES_PROPERTY → HeatingZonesGunComponent.HeatingZonesGunComponent.vehicleMechanicKey (Runtime property descriptor)
- HeatingZonesGunComponent.HeatingZonesGunComponent — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- HeatingZonesGunComponent.HeatingZonesGunComponent — INHERITS → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- HeatingZonesGunComponent.HeatingZonesGunComponent — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- HeatingZonesGunComponent.HeatingZonesGunMechanicState — DECLARES_METHOD → HeatingZonesGunComponent.HeatingZonesGunMechanicState.fromComponentStatus (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunMechanicState — DECLARES_METHOD → HeatingZonesGunComponent.HeatingZonesGunMechanicState.isTransition (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunMechanicState — DECLARES_PROPERTY → HeatingZonesGunComponent.HeatingZonesGunMechanicState.heatingZoneState (Runtime property descriptor)
- HeatingZonesGunComponent.HeatingZonesGunMechanicState — DECLARES_PROPERTY → HeatingZonesGunComponent.HeatingZonesGunMechanicState.isComfortZone (Runtime property descriptor)
- HeatingZonesGunComponent.HeatingZonesGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState (Runtime class __bases__)
- HeatingZonesGunComponent.IGunMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- HeatingZonesGunComponent.IGunMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- HeatingZonesGunComponent.IMechanicStatesComponent — DECLARES_METHOD → HeatingZonesGunComponent.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- HeatingZonesGunComponent.IMechanicStatesComponent — DECLARES_PROPERTY → HeatingZonesGunComponent.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- HeatingZonesGunComponent.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- HeatingZonesGunComponent.ReprInjector — DECLARES_METHOD → HeatingZonesGunComponent.ReprInjector.simple (Runtime class dictionary)
- HeatingZonesGunComponent.ReprInjector — DECLARES_METHOD → HeatingZonesGunComponent.ReprInjector.withParent (Runtime class dictionary)
- HeatingZonesGunComponent.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_METHOD → HeatingZonesGunComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent — DECLARES_PROPERTY → HeatingZonesGunComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- HeatingZonesGunComponent.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- HeatingZonesGunComponent.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- HeatingZonesGunComponent.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- HeatingZonesGunComponent.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- HeatingZonesGunComponent.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- HeatingZonesGunComponent.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- HeatingZonesGunComponent.VehicleMechanicKey — DECLARES_PROPERTY → HeatingZonesGunComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- HeatingZonesGunComponent.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- HeatingZonesGunComponent — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams (Instance found in module global namespace)
- HeatingZonesGunComponent — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState (Instance found in module global namespace)
- HeatingZonesGunComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:08Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 68 relationships.
