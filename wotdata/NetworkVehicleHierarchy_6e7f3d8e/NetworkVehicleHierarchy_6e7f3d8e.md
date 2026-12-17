# NetworkVehicleHierarchy runtime API

- Module: NetworkVehicleHierarchy
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:26Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### NetworkVehicleHierarchy

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "NetworkVehicleHierarchy", 
    "VehicleDynamicComponent", 
    "absolute_import", 
    "createClientVehicleHierarchy", 
    "removeClientVehicleHierarchy"
  ]
}

### NetworkVehicleHierarchy.NetworkVehicleHierarchy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_NetworkVehicleHierarchy__create", 
    "_onAppearanceReady", 
    "onDestroy"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent"
  ]
}

### NetworkVehicleHierarchy.NetworkVehicleHierarchy._NetworkVehicleHierarchy__create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.NetworkVehicleHierarchy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkVehicleHierarchy.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkVehicleHierarchy.NetworkVehicleHierarchy._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.NetworkVehicleHierarchy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkVehicleHierarchy.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkVehicleHierarchy.NetworkVehicleHierarchy.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.NetworkVehicleHierarchy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkVehicleHierarchy.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkVehicleHierarchy.VehicleDynamicComponent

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

### NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

### NetworkVehicleHierarchy.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent", 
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

### NetworkVehicleHierarchy.createClientVehicleHierarchy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createClientVehicleHierarchy(arg0: cgf::GameObject, arg1: Slot2NetworkID, arg2: bool) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "createClientVehicleHierarchy(arg0: cgf::GameObject, arg1: Slot2NetworkID, arg2: bool) -> bool\n", 
    "kind": "native_callable"
  }
}

### NetworkVehicleHierarchy.removeClientVehicleHierarchy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

removeClientVehicleHierarchy(arg0: cgf::GameObject) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "removeClientVehicleHierarchy(arg0: cgf::GameObject) -> bool\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- NetworkVehicleHierarchy.NetworkVehicleHierarchy — DECLARES_METHOD → NetworkVehicleHierarchy.NetworkVehicleHierarchy._NetworkVehicleHierarchy__create (Runtime class dictionary)
- NetworkVehicleHierarchy.NetworkVehicleHierarchy — DECLARES_METHOD → NetworkVehicleHierarchy.NetworkVehicleHierarchy._onAppearanceReady (Runtime class dictionary)
- NetworkVehicleHierarchy.NetworkVehicleHierarchy — DECLARES_METHOD → NetworkVehicleHierarchy.NetworkVehicleHierarchy.onDestroy (Runtime class dictionary)
- NetworkVehicleHierarchy.NetworkVehicleHierarchy — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_METHOD → NetworkVehicleHierarchy.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent — DECLARES_PROPERTY → NetworkVehicleHierarchy.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- NetworkVehicleHierarchy.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- NetworkVehicleHierarchy.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- NetworkVehicleHierarchy.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- NetworkVehicleHierarchy.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- NetworkVehicleHierarchy.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:26Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 36 relationships.
