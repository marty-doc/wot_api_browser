# vehicles.components.vehicle_prefabs runtime API

- Module: vehicles.components.vehicle_prefabs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:34Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### vehicles.components.vehicle_prefabs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CGF", 
    "ContainersListener", 
    "IComponentLifeCycleListenerLogic", 
    "SequenceIDGenerator", 
    "VehicleMechanicPrefabSpawner", 
    "VehiclePrefabSetsSpawner", 
    "VehiclePrefabSpawner", 
    "_logger", 
    "absolute_import", 
    "createMechanicPrefabSpawner", 
    "eventHandler", 
    "loadAppearancePrefab", 
    "logging", 
    "partial", 
    "typing", 
    "weakref"
  ]
}

### vehicles.components.vehicle_prefabs.ContainersListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

### vehicles.components.vehicle_prefabs.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.ContainersListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.ContainersListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "events", 
      "raiseException"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "onComponentAppearanceReady", 
    "onComponentAppearanceReset", 
    "onComponentAvatarReady", 
    "onComponentDestroyed", 
    "onComponentParamsCollected"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentAppearanceReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentAppearanceReset

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentAvatarReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentParamsCollected

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.components.vehicle_prefabs.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.components.vehicle_prefabs.SequenceIDGenerator"
}

### vehicles.components.vehicle_prefabs.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.components.vehicle_prefabs.SequenceIDGenerator"
}

### vehicles.components.vehicle_prefabs.VehicleMechanicPrefabSpawner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_PREFABS_SET_KEY", 
    "_getPrefabsSets"
  ], 
  "bases": [
    "vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner"
  ]
}

### vehicles.components.vehicle_prefabs.VehicleMechanicPrefabSpawner._getPrefabsSets

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.VehicleMechanicPrefabSpawner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_prefabs.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_PREFABS_SET_KEY", 
    "_getPrefabPath", 
    "_getPrefabsSets"
  ], 
  "bases": [
    "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner"
  ]
}

### vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner._getPrefabPath

- Kind: method
- Signature: (self, typeDescriptor, skin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeDescriptor", 
      "skin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_prefabs.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner._getPrefabsSets

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_prefabs.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_DEFAULT_OUTFIT", 
    "_VehiclePrefabSpawner__logMessage", 
    "_VehiclePrefabSpawner__onComponentPrefabLoaded", 
    "_VehiclePrefabSpawner__removePrefabRoot", 
    "_getPrefabPath", 
    "onComponentAppearanceReady", 
    "onComponentAppearanceReset", 
    "onComponentDestroyed", 
    "onComponentParamsCollected"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner._VehiclePrefabSpawner__logMessage

- Kind: method
- Signature: (self, logMethod, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "logMethod", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_prefabs.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner._VehiclePrefabSpawner__onComponentPrefabLoaded

- Kind: method
- Signature: (self, sequenceID, root, _, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "sequenceID", 
      "root", 
      "_", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_prefabs.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner._VehiclePrefabSpawner__removePrefabRoot

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_prefabs.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner._getPrefabPath

- Kind: method
- Signature: (self, typeDescriptor, skin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeDescriptor", 
      "skin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_prefabs.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner.onComponentAppearanceReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_prefabs.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner.onComponentAppearanceReset

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_prefabs.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner.onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_prefabs.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner.onComponentParamsCollected

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_prefabs.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### vehicles.components.vehicle_prefabs.createMechanicPrefabSpawner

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

### vehicles.components.vehicle_prefabs.eventHandler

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

### vehicles.components.vehicle_prefabs.loadAppearancePrefab

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "prefab", 
      "appearance", 
      "postLoadCallback", 
      "removeOnDeath"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 1185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.vehicle_prefabs.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.components.vehicle_prefabs.ContainersListener — DECLARES_METHOD → vehicles.components.vehicle_prefabs.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.ContainersListener — DECLARES_METHOD → vehicles.components.vehicle_prefabs.ContainersListener.subscribeTo (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.ContainersListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.components.vehicle_prefabs.ContainersListener — INHERITS → events_handler.EventsHandler (Runtime class __bases__)
- vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentAppearanceReady (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentAppearanceReset (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentAvatarReady (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentDestroyed (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentParamsCollected (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.components.vehicle_prefabs.SequenceIDGenerator — DECLARES_METHOD → vehicles.components.vehicle_prefabs.SequenceIDGenerator.clear (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.SequenceIDGenerator — DECLARES_METHOD → vehicles.components.vehicle_prefabs.SequenceIDGenerator.max (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.SequenceIDGenerator — DECLARES_METHOD → vehicles.components.vehicle_prefabs.SequenceIDGenerator.next (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.SequenceIDGenerator — DECLARES_PROPERTY → vehicles.components.vehicle_prefabs.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- vehicles.components.vehicle_prefabs.SequenceIDGenerator — DECLARES_PROPERTY → vehicles.components.vehicle_prefabs.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- vehicles.components.vehicle_prefabs.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.components.vehicle_prefabs.VehicleMechanicPrefabSpawner — DECLARES_METHOD → vehicles.components.vehicle_prefabs.VehicleMechanicPrefabSpawner._getPrefabsSets (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehicleMechanicPrefabSpawner — INHERITS → vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner (Runtime class __bases__)
- vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner — DECLARES_METHOD → vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner._getPrefabPath (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner — DECLARES_METHOD → vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner._getPrefabsSets (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner — INHERITS → vehicles.components.vehicle_prefabs.VehiclePrefabSpawner (Runtime class __bases__)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner — DECLARES_METHOD → vehicles.components.vehicle_prefabs.VehiclePrefabSpawner._VehiclePrefabSpawner__logMessage (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner — DECLARES_METHOD → vehicles.components.vehicle_prefabs.VehiclePrefabSpawner._VehiclePrefabSpawner__onComponentPrefabLoaded (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner — DECLARES_METHOD → vehicles.components.vehicle_prefabs.VehiclePrefabSpawner._VehiclePrefabSpawner__removePrefabRoot (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner — DECLARES_METHOD → vehicles.components.vehicle_prefabs.VehiclePrefabSpawner._getPrefabPath (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner — DECLARES_METHOD → vehicles.components.vehicle_prefabs.VehiclePrefabSpawner.onComponentAppearanceReady (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner — DECLARES_METHOD → vehicles.components.vehicle_prefabs.VehiclePrefabSpawner.onComponentAppearanceReset (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner — DECLARES_METHOD → vehicles.components.vehicle_prefabs.VehiclePrefabSpawner.onComponentDestroyed (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner — DECLARES_METHOD → vehicles.components.vehicle_prefabs.VehiclePrefabSpawner.onComponentParamsCollected (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner — INHERITS → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- vehicles.components.vehicle_prefabs.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.components.vehicle_prefabs — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicles.components.vehicle_prefabs — IMPORTS → CGF (Runtime module namespace reference)
- vehicles.components.vehicle_prefabs — IMPORTS → logging (Runtime module namespace reference)
- vehicles.components.vehicle_prefabs — IMPORTS → typing (Runtime module namespace reference)
- vehicles.components.vehicle_prefabs — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:34Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 37 relationships.
