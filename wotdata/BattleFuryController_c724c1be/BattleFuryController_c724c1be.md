# BattleFuryController runtime API

- Module: BattleFuryController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:34Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### BattleFuryController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleFuryController", 
    "BattleFuryState", 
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
    "typing"
  ]
}

### BattleFuryController.BattleFuryController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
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

### BattleFuryController.BattleFuryController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.BattleFuryController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BattleFuryController.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleFuryController.BattleFuryController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.BattleFuryController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/BattleFuryController.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### BattleFuryController.BattleFuryController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.BattleFuryController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BattleFuryController.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleFuryController.BattleFuryController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.BattleFuryController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BattleFuryController.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleFuryController.BattleFuryController.set_abilityState

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.BattleFuryController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/BattleFuryController.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### BattleFuryController.BattleFuryController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleFuryController.BattleFuryController"
}

### BattleFuryController.BattleFuryController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleFuryController.BattleFuryController"
}

### BattleFuryController.BattleFuryState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "duration", 
    "fromComponentStatus", 
    "isTransition", 
    "progress"
  ], 
  "bases": [
    "BattleFuryController.BattleFuryState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### BattleFuryController.BattleFuryState.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleFuryController.BattleFuryState"
}

### BattleFuryController.BattleFuryState.fromComponentStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.BattleFuryState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "status"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BattleFuryController.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleFuryController.BattleFuryState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.BattleFuryState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BattleFuryController.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleFuryController.BattleFuryState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleFuryController.BattleFuryState"
}

### BattleFuryController.IMechanicComponent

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

### BattleFuryController.IMechanicState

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

### BattleFuryController.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.IMechanicState", 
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

### BattleFuryController.IMechanicStatesComponent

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

### BattleFuryController.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.IMechanicStatesComponent", 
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

### BattleFuryController.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleFuryController.IMechanicStatesComponent"
}

### BattleFuryController.ReprInjector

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

### BattleFuryController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.ReprInjector", 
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

### BattleFuryController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.ReprInjector", 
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

### BattleFuryController.VehicleDynamicComponent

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

### BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

### BattleFuryController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFuryController.VehicleDynamicComponent", 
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

### BattleFuryController.VehicleMechanicKey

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

### BattleFuryController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleFuryController.VehicleMechanicKey"
}

### BattleFuryController.VehicleMechanicKeys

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

### BattleFuryController.createMechanicPrefabSpawner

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

### BattleFuryController.createMechanicStatesEvents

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- BattleFuryController.BattleFuryController — DECLARES_METHOD → BattleFuryController.BattleFuryController._onAppearanceReady (Runtime class dictionary)
- BattleFuryController.BattleFuryController — DECLARES_METHOD → BattleFuryController.BattleFuryController._onComponentAppearanceUpdate (Runtime class dictionary)
- BattleFuryController.BattleFuryController — DECLARES_METHOD → BattleFuryController.BattleFuryController.getMechanicState (Runtime class dictionary)
- BattleFuryController.BattleFuryController — DECLARES_METHOD → BattleFuryController.BattleFuryController.onDestroy (Runtime class dictionary)
- BattleFuryController.BattleFuryController — DECLARES_METHOD → BattleFuryController.BattleFuryController.set_abilityState (Runtime class dictionary)
- BattleFuryController.BattleFuryController — DECLARES_PROPERTY → BattleFuryController.BattleFuryController.statesEvents (Runtime property descriptor)
- BattleFuryController.BattleFuryController — DECLARES_PROPERTY → BattleFuryController.BattleFuryController.vehicleMechanicKey (Runtime property descriptor)
- BattleFuryController.BattleFuryController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- BattleFuryController.BattleFuryController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- BattleFuryController.BattleFuryController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- BattleFuryController.BattleFuryState — DECLARES_METHOD → BattleFuryController.BattleFuryState.fromComponentStatus (Runtime class dictionary)
- BattleFuryController.BattleFuryState — DECLARES_METHOD → BattleFuryController.BattleFuryState.isTransition (Runtime class dictionary)
- BattleFuryController.BattleFuryState — DECLARES_PROPERTY → BattleFuryController.BattleFuryState.duration (Runtime property descriptor)
- BattleFuryController.BattleFuryState — DECLARES_PROPERTY → BattleFuryController.BattleFuryState.progress (Runtime property descriptor)
- BattleFuryController.BattleFuryState — INHERITS → BattleFuryController.BattleFuryState (Runtime class __bases__)
- BattleFuryController.BattleFuryState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- BattleFuryController.IMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- BattleFuryController.IMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- BattleFuryController.IMechanicStatesComponent — DECLARES_METHOD → BattleFuryController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- BattleFuryController.IMechanicStatesComponent — DECLARES_PROPERTY → BattleFuryController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- BattleFuryController.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleFuryController.IMechanicState — DECLARES_METHOD → BattleFuryController.IMechanicState.isTransition (Runtime class dictionary)
- BattleFuryController.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleFuryController.ReprInjector — DECLARES_METHOD → BattleFuryController.ReprInjector.simple (Runtime class dictionary)
- BattleFuryController.ReprInjector — DECLARES_METHOD → BattleFuryController.ReprInjector.withParent (Runtime class dictionary)
- BattleFuryController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_METHOD → BattleFuryController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent — DECLARES_PROPERTY → BattleFuryController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- BattleFuryController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- BattleFuryController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- BattleFuryController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- BattleFuryController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- BattleFuryController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- BattleFuryController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleFuryController.VehicleMechanicKey — DECLARES_PROPERTY → BattleFuryController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- BattleFuryController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- BattleFuryController — IMPORTS → BigWorld (Runtime module namespace reference)
- BattleFuryController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:34Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 63 relationships.
