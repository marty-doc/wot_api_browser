# events_containers.components.life_cycle.interfaces runtime API

- Module: events_containers.components.life_cycle.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:37Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### events_containers.components.life_cycle.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IClientEventsContainer", 
    "IClientEventsContainerListener", 
    "IComponentLifeCycleEvents", 
    "IComponentLifeCycleEventsLogic", 
    "IComponentLifeCycleListener", 
    "IComponentLifeCycleListenerLogic", 
    "ILifeCycleComponent", 
    "absolute_import", 
    "typing"
  ]
}

### events_containers.components.life_cycle.interfaces.IClientEventsContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "attachCFGEvents", 
    "debugEvents", 
    "destroy", 
    "hasListeners", 
    "lateSubscribe", 
    "onEventsContainerDestroy", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### events_containers.components.life_cycle.interfaces.IClientEventsContainer.attachCFGEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.interfaces.IClientEventsContainer.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.interfaces.IClientEventsContainer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.interfaces.IClientEventsContainer.hasListeners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainer"
}

### events_containers.components.life_cycle.interfaces.IClientEventsContainer.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.interfaces.IClientEventsContainer.unsubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.interfaces.IClientEventsContainerListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo", 
    "unsubscribeFrom"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### events_containers.components.life_cycle.interfaces.IClientEventsContainerListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.interfaces.IClientEventsContainerListener.subscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.interfaces.IClientEventsContainerListener.unsubscribeFrom

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic"
  ]
}

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "onComponentAppearanceReady", 
    "onComponentAppearanceReset", 
    "onComponentAvatarReady", 
    "onComponentDestroyed", 
    "onComponentParamsCollected", 
    "processAppearanceReady", 
    "processAppearanceReset", 
    "processComponentAvatarReady", 
    "processParamsCollected"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic.processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic.processAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic.processComponentAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic.processParamsCollected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic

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

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentAppearanceReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic", 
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

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentAppearanceReset

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic", 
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

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentAvatarReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic", 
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

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic", 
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

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentParamsCollected

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic", 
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

### events_containers.components.life_cycle.interfaces.ILifeCycleComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getComponentParams", 
    "lifeCycleEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### events_containers.components.life_cycle.interfaces.ILifeCycleComponent.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.interfaces.ILifeCycleComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_containers.components.life_cycle.interfaces.ILifeCycleComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- events_containers.components.life_cycle.interfaces.IClientEventsContainerListener — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IClientEventsContainerListener — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IClientEventsContainerListener — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IClientEventsContainerListener — INHERITS → __builtin__.object (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.IClientEventsContainer — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IClientEventsContainer — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IClientEventsContainer.debugEvents (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IClientEventsContainer — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IClientEventsContainer.destroy (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IClientEventsContainer — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IClientEventsContainer — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IClientEventsContainer — DECLARES_PROPERTY → events_containers.components.life_cycle.interfaces.IClientEventsContainer.hasListeners (Runtime property descriptor)
- events_containers.components.life_cycle.interfaces.IClientEventsContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic.processAppearanceReady (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic.processAppearanceReset (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic.processComponentAvatarReady (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic.processParamsCollected (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleEvents — INHERITS → events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentAppearanceReady (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentAppearanceReset (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentAvatarReady (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentDestroyed (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentParamsCollected (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleListener — INHERITS → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.ILifeCycleComponent — DECLARES_METHOD → events_containers.components.life_cycle.interfaces.ILifeCycleComponent.getComponentParams (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.ILifeCycleComponent — DECLARES_PROPERTY → events_containers.components.life_cycle.interfaces.ILifeCycleComponent.lifeCycleEvents (Runtime property descriptor)
- events_containers.components.life_cycle.interfaces.ILifeCycleComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:37Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 30 relationships.
