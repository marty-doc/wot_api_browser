# DualAccuracy runtime API

- Module: DualAccuracy
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:23Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### DualAccuracy

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DUAL_ACCURACY_STATE", 
    "DualAccuracy", 
    "Event", 
    "IGunMechanicComponent", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "_DEFAULT_ACCURACY_FACTOR", 
    "absolute_import", 
    "division"
  ]
}

### DualAccuracy.DUAL_ACCURACY_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ACTIVE", 
    "NONE", 
    "NOT_ACTIVE", 
    "toString"
  ], 
  "bases": []
}

### DualAccuracy.DUAL_ACCURACY_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.DUAL_ACCURACY_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DualAccuracy.DualAccuracy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_collectComponentParams", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "getComponentParams", 
    "getCurrentDualAccuracyFactor", 
    "getDualAccuracyFactor", 
    "isActive", 
    "onDestroy", 
    "set_state", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent"
  ]
}

### DualAccuracy.DualAccuracy._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.DualAccuracy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DualAccuracy.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DualAccuracy.DualAccuracy._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.DualAccuracy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/DualAccuracy.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### DualAccuracy.DualAccuracy._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.DualAccuracy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DualAccuracy.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DualAccuracy.DualAccuracy.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.DualAccuracy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DualAccuracy.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DualAccuracy.DualAccuracy.getCurrentDualAccuracyFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.DualAccuracy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DualAccuracy.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DualAccuracy.DualAccuracy.getDualAccuracyFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.DualAccuracy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DualAccuracy.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DualAccuracy.DualAccuracy.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.DualAccuracy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DualAccuracy.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DualAccuracy.DualAccuracy.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.DualAccuracy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DualAccuracy.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DualAccuracy.DualAccuracy.set_state

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.DualAccuracy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/DualAccuracy.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DualAccuracy.DualAccuracy.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DualAccuracy.DualAccuracy"
}

### DualAccuracy.IGunMechanicComponent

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

### DualAccuracy.ReprInjector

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

### DualAccuracy.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.ReprInjector", 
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

### DualAccuracy.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.ReprInjector", 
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

### DualAccuracy.VehicleDynamicComponent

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

### DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

### DualAccuracy.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DualAccuracy.VehicleDynamicComponent", 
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

### DualAccuracy.VehicleMechanicKey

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

### DualAccuracy.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DualAccuracy.VehicleMechanicKey"
}

### DualAccuracy.VehicleMechanicKeys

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

### DualAccuracy._DEFAULT_ACCURACY_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- DualAccuracy.DUAL_ACCURACY_STATE — DECLARES_METHOD → DualAccuracy.DUAL_ACCURACY_STATE.toString (Runtime class dictionary)
- DualAccuracy.DualAccuracy — DECLARES_METHOD → DualAccuracy.DualAccuracy._collectComponentParams (Runtime class dictionary)
- DualAccuracy.DualAccuracy — DECLARES_METHOD → DualAccuracy.DualAccuracy._onComponentAppearanceUpdate (Runtime class dictionary)
- DualAccuracy.DualAccuracy — DECLARES_METHOD → DualAccuracy.DualAccuracy._onComponentAvatarUpdate (Runtime class dictionary)
- DualAccuracy.DualAccuracy — DECLARES_METHOD → DualAccuracy.DualAccuracy.getComponentParams (Runtime class dictionary)
- DualAccuracy.DualAccuracy — DECLARES_METHOD → DualAccuracy.DualAccuracy.getCurrentDualAccuracyFactor (Runtime class dictionary)
- DualAccuracy.DualAccuracy — DECLARES_METHOD → DualAccuracy.DualAccuracy.getDualAccuracyFactor (Runtime class dictionary)
- DualAccuracy.DualAccuracy — DECLARES_METHOD → DualAccuracy.DualAccuracy.isActive (Runtime class dictionary)
- DualAccuracy.DualAccuracy — DECLARES_METHOD → DualAccuracy.DualAccuracy.onDestroy (Runtime class dictionary)
- DualAccuracy.DualAccuracy — DECLARES_METHOD → DualAccuracy.DualAccuracy.set_state (Runtime class dictionary)
- DualAccuracy.DualAccuracy — DECLARES_PROPERTY → DualAccuracy.DualAccuracy.vehicleMechanicKey (Runtime property descriptor)
- DualAccuracy.DualAccuracy — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- DualAccuracy.DualAccuracy — INHERITS → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- DualAccuracy.IGunMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- DualAccuracy.IGunMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- DualAccuracy.ReprInjector — DECLARES_METHOD → DualAccuracy.ReprInjector.simple (Runtime class dictionary)
- DualAccuracy.ReprInjector — DECLARES_METHOD → DualAccuracy.ReprInjector.withParent (Runtime class dictionary)
- DualAccuracy.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_METHOD → DualAccuracy.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent — DECLARES_PROPERTY → DualAccuracy.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- DualAccuracy.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- DualAccuracy.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- DualAccuracy.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- DualAccuracy.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- DualAccuracy.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- DualAccuracy.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- DualAccuracy.VehicleMechanicKey — DECLARES_PROPERTY → DualAccuracy.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- DualAccuracy.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- DualAccuracy — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:23Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 54 relationships.
