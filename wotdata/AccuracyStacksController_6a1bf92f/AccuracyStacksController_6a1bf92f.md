# AccuracyStacksController runtime API

- Module: AccuracyStacksController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:38Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### AccuracyStacksController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AccuracyStacksController", 
    "AccuracyStacksState", 
    "BigWorld", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

### AccuracyStacksController.AccuracyStacksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onDestroy", 
    "set_abilityState", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### AccuracyStacksController.AccuracyStacksController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.AccuracyStacksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AccuracyStacksController.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccuracyStacksController.AccuracyStacksController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.AccuracyStacksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AccuracyStacksController.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccuracyStacksController.AccuracyStacksController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.AccuracyStacksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AccuracyStacksController.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AccuracyStacksController.AccuracyStacksController.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.AccuracyStacksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AccuracyStacksController.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccuracyStacksController.AccuracyStacksController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.AccuracyStacksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AccuracyStacksController.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccuracyStacksController.AccuracyStacksController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.AccuracyStacksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AccuracyStacksController.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccuracyStacksController.AccuracyStacksController.set_abilityState

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.AccuracyStacksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/AccuracyStacksController.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AccuracyStacksController.AccuracyStacksController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AccuracyStacksController.AccuracyStacksController"
}

### AccuracyStacksController.AccuracyStacksController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AccuracyStacksController.AccuracyStacksController"
}

### AccuracyStacksController.AccuracyStacksState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition", 
    "progress"
  ], 
  "bases": [
    "AccuracyStacksController.AccuracyStacksState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### AccuracyStacksController.AccuracyStacksState.fromComponentStatus

- Kind: method
- Signature: (cls, status, stackDuration, speedThreshold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.AccuracyStacksState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "status", 
      "stackDuration", 
      "speedThreshold"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AccuracyStacksController.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccuracyStacksController.AccuracyStacksState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.AccuracyStacksState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AccuracyStacksController.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccuracyStacksController.AccuracyStacksState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AccuracyStacksController.AccuracyStacksState"
}

### AccuracyStacksController.IMechanicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

### AccuracyStacksController.IMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AccuracyStacksController.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.IMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccuracyStacksController.IMechanicStatesComponent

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

### AccuracyStacksController.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.IMechanicStatesComponent", 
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

### AccuracyStacksController.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AccuracyStacksController.IMechanicStatesComponent"
}

### AccuracyStacksController.ReprInjector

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

### AccuracyStacksController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.ReprInjector", 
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

### AccuracyStacksController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.ReprInjector", 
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

### AccuracyStacksController.VehicleDynamicComponent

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

### AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

### AccuracyStacksController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent", 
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

### AccuracyStacksController.VehicleMechanicKey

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

### AccuracyStacksController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AccuracyStacksController.VehicleMechanicKey"
}

### AccuracyStacksController.VehicleMechanicKeys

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

### AccuracyStacksController.createMechanicPrefabSpawner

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

### AccuracyStacksController.createMechanicStatesEvents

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

### AccuracyStacksController.getVehicleDescrMechanicParams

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

- AccuracyStacksController.AccuracyStacksController — DECLARES_METHOD → AccuracyStacksController.AccuracyStacksController._collectComponentParams (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksController — DECLARES_METHOD → AccuracyStacksController.AccuracyStacksController._onAppearanceReady (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksController — DECLARES_METHOD → AccuracyStacksController.AccuracyStacksController._onComponentAppearanceUpdate (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksController — DECLARES_METHOD → AccuracyStacksController.AccuracyStacksController.getComponentParams (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksController — DECLARES_METHOD → AccuracyStacksController.AccuracyStacksController.getMechanicState (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksController — DECLARES_METHOD → AccuracyStacksController.AccuracyStacksController.onDestroy (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksController — DECLARES_METHOD → AccuracyStacksController.AccuracyStacksController.set_abilityState (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksController — DECLARES_PROPERTY → AccuracyStacksController.AccuracyStacksController.statesEvents (Runtime property descriptor)
- AccuracyStacksController.AccuracyStacksController — DECLARES_PROPERTY → AccuracyStacksController.AccuracyStacksController.vehicleMechanicKey (Runtime property descriptor)
- AccuracyStacksController.AccuracyStacksController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- AccuracyStacksController.AccuracyStacksController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- AccuracyStacksController.AccuracyStacksController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- AccuracyStacksController.AccuracyStacksState — DECLARES_METHOD → AccuracyStacksController.AccuracyStacksState.fromComponentStatus (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksState — DECLARES_METHOD → AccuracyStacksController.AccuracyStacksState.isTransition (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksState — DECLARES_PROPERTY → AccuracyStacksController.AccuracyStacksState.progress (Runtime property descriptor)
- AccuracyStacksController.AccuracyStacksState — INHERITS → AccuracyStacksController.AccuracyStacksState (Runtime class __bases__)
- AccuracyStacksController.AccuracyStacksState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- AccuracyStacksController.IMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- AccuracyStacksController.IMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- AccuracyStacksController.IMechanicStatesComponent — DECLARES_METHOD → AccuracyStacksController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- AccuracyStacksController.IMechanicStatesComponent — DECLARES_PROPERTY → AccuracyStacksController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- AccuracyStacksController.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- AccuracyStacksController.IMechanicState — DECLARES_METHOD → AccuracyStacksController.IMechanicState.isTransition (Runtime class dictionary)
- AccuracyStacksController.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- AccuracyStacksController.ReprInjector — DECLARES_METHOD → AccuracyStacksController.ReprInjector.simple (Runtime class dictionary)
- AccuracyStacksController.ReprInjector — DECLARES_METHOD → AccuracyStacksController.ReprInjector.withParent (Runtime class dictionary)
- AccuracyStacksController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_METHOD → AccuracyStacksController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent — DECLARES_PROPERTY → AccuracyStacksController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- AccuracyStacksController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AccuracyStacksController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- AccuracyStacksController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- AccuracyStacksController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- AccuracyStacksController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- AccuracyStacksController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- AccuracyStacksController.VehicleMechanicKey — DECLARES_PROPERTY → AccuracyStacksController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- AccuracyStacksController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- AccuracyStacksController — IMPORTS → BigWorld (Runtime module namespace reference)
- AccuracyStacksController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:38Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 64 relationships.
