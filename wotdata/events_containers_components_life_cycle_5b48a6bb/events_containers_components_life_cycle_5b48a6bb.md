# events_containers.components.life_cycle runtime API

- Module: events_containers.components.life_cycle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:36Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### events_containers.components.life_cycle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ComponentLifeCycleEvents", 
    "IComponentLifeCycleEvents", 
    "IComponentLifeCycleListener", 
    "IComponentLifeCycleListenerLogic", 
    "ILifeCycleComponent", 
    "absolute_import", 
    "activateEventsContainer", 
    "createComponentLifeCycleEvents", 
    "events", 
    "interfaces", 
    "isLifeCycleComponent", 
    "typing"
  ]
}

### events_containers.components.life_cycle.ComponentLifeCycleEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ComponentLifeCycleEvents__lateAppearanceReady", 
    "_ComponentLifeCycleEvents__lateParamsCollected", 
    "_createEventsDebugger", 
    "_getComponent", 
    "destroy", 
    "lateSubscribe", 
    "processAppearanceReady", 
    "processAppearanceReset", 
    "processComponentAvatarReady", 
    "processParamsCollected"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic"
  ]
}

### events_containers.components.life_cycle.ComponentLifeCycleEvents._ComponentLifeCycleEvents__lateAppearanceReady

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.ComponentLifeCycleEvents._ComponentLifeCycleEvents__lateParamsCollected

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/events.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.ComponentLifeCycleEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/events.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.ComponentLifeCycleEvents._getComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/events.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.ComponentLifeCycleEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/events.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.ComponentLifeCycleEvents.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.ComponentLifeCycleEvents.processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/events.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.ComponentLifeCycleEvents.processAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/events.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.ComponentLifeCycleEvents.processComponentAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/events.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.ComponentLifeCycleEvents.processParamsCollected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/events.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.IComponentLifeCycleEvents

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

### events_containers.components.life_cycle.IComponentLifeCycleListener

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

### events_containers.components.life_cycle.IComponentLifeCycleListenerLogic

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

### events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentAppearanceReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.IComponentLifeCycleListenerLogic", 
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

### events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentAppearanceReset

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.IComponentLifeCycleListenerLogic", 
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

### events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentAvatarReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.IComponentLifeCycleListenerLogic", 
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

### events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.IComponentLifeCycleListenerLogic", 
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

### events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentParamsCollected

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.IComponentLifeCycleListenerLogic", 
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

### events_containers.components.life_cycle.ILifeCycleComponent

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

### events_containers.components.life_cycle.ILifeCycleComponent.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.ILifeCycleComponent", 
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

### events_containers.components.life_cycle.ILifeCycleComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_containers.components.life_cycle.ILifeCycleComponent"
}

### events_containers.components.life_cycle.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "withDebug", 
      "withCGF"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.createComponentLifeCycleEvents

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

### events_containers.components.life_cycle.isLifeCycleComponent

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/__init__.py", 
    "first_line": 21, 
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

- events_containers.components.life_cycle.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.ComponentLifeCycleEvents._ComponentLifeCycleEvents__lateAppearanceReady (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.ComponentLifeCycleEvents._ComponentLifeCycleEvents__lateParamsCollected (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.ComponentLifeCycleEvents._createEventsDebugger (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.ComponentLifeCycleEvents._getComponent (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.ComponentLifeCycleEvents.destroy (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.ComponentLifeCycleEvents.lateSubscribe (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.ComponentLifeCycleEvents.processAppearanceReady (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.ComponentLifeCycleEvents.processAppearanceReset (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.ComponentLifeCycleEvents.processComponentAvatarReady (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.ComponentLifeCycleEvents.processParamsCollected (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- events_containers.components.life_cycle.ComponentLifeCycleEvents — INHERITS → events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic (Runtime class __bases__)
- events_containers.components.life_cycle.IComponentLifeCycleEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- events_containers.components.life_cycle.IComponentLifeCycleEvents — INHERITS → events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic (Runtime class __bases__)
- events_containers.components.life_cycle.IComponentLifeCycleListenerLogic — DECLARES_METHOD → events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentAppearanceReady (Runtime class dictionary)
- events_containers.components.life_cycle.IComponentLifeCycleListenerLogic — DECLARES_METHOD → events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentAppearanceReset (Runtime class dictionary)
- events_containers.components.life_cycle.IComponentLifeCycleListenerLogic — DECLARES_METHOD → events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentAvatarReady (Runtime class dictionary)
- events_containers.components.life_cycle.IComponentLifeCycleListenerLogic — DECLARES_METHOD → events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentDestroyed (Runtime class dictionary)
- events_containers.components.life_cycle.IComponentLifeCycleListenerLogic — DECLARES_METHOD → events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentParamsCollected (Runtime class dictionary)
- events_containers.components.life_cycle.IComponentLifeCycleListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- events_containers.components.life_cycle.IComponentLifeCycleListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- events_containers.components.life_cycle.IComponentLifeCycleListener — INHERITS → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- events_containers.components.life_cycle.ILifeCycleComponent — DECLARES_METHOD → events_containers.components.life_cycle.ILifeCycleComponent.getComponentParams (Runtime class dictionary)
- events_containers.components.life_cycle.ILifeCycleComponent — DECLARES_PROPERTY → events_containers.components.life_cycle.ILifeCycleComponent.lifeCycleEvents (Runtime property descriptor)
- events_containers.components.life_cycle.ILifeCycleComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- events_containers.components.life_cycle — IMPORTS → events_containers.components.life_cycle.events (Runtime module namespace reference)
- events_containers.components.life_cycle — IMPORTS → events_containers.components.life_cycle.interfaces (Runtime module namespace reference)
- events_containers.components.life_cycle — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:36Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 28 relationships.
