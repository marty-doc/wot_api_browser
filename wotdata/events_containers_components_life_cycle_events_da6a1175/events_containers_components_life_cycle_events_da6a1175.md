# events_containers.components.life_cycle.events runtime API

- Module: events_containers.components.life_cycle.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:36Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### events_containers.components.life_cycle.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ClientComponentEventsDebugger", 
    "ClientEventsContainer", 
    "ComponentLifeCycleEvents", 
    "ComponentLifeCycleEventsDebugger", 
    "IComponentLifeCycleEventsLogic", 
    "absolute_import", 
    "typing", 
    "weakref"
  ]
}

### events_containers.components.life_cycle.events.ClientComponentEventsDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_EVENTS_DEBUG_PREFIX", 
    "_getDebugPrefix"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerDebugger"
  ]
}

### events_containers.components.life_cycle.events.ClientComponentEventsDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.ClientComponentEventsDebugger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/common/events.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.events.ClientEventsContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "_createLateEvent", 
    "_createTimeIntervalEvent", 
    "hasListeners"
  ], 
  "bases": [
    "events_container.EventsContainer", 
    "events_containers.common.containers.interfaces.IClientEventsContainer"
  ]
}

### events_containers.components.life_cycle.events.ClientEventsContainer._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.ClientEventsContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.events.ClientEventsContainer._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.ClientEventsContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.events.ClientEventsContainer._createLateEvent

- Kind: method
- Signature: (self, lateCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.ClientEventsContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lateCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.events.ClientEventsContainer._createTimeIntervalEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.ClientEventsContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "interval", 
      "timeCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.events.ClientEventsContainer.hasListeners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_containers.components.life_cycle.events.ClientEventsContainer"
}

### events_containers.components.life_cycle.events.ComponentLifeCycleEvents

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

### events_containers.components.life_cycle.events.ComponentLifeCycleEvents._ComponentLifeCycleEvents__lateAppearanceReady

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.ComponentLifeCycleEvents", 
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

### events_containers.components.life_cycle.events.ComponentLifeCycleEvents._ComponentLifeCycleEvents__lateParamsCollected

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.ComponentLifeCycleEvents", 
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

### events_containers.components.life_cycle.events.ComponentLifeCycleEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.ComponentLifeCycleEvents", 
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

### events_containers.components.life_cycle.events.ComponentLifeCycleEvents._getComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.ComponentLifeCycleEvents", 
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

### events_containers.components.life_cycle.events.ComponentLifeCycleEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.ComponentLifeCycleEvents", 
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

### events_containers.components.life_cycle.events.ComponentLifeCycleEvents.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.ComponentLifeCycleEvents", 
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

### events_containers.components.life_cycle.events.ComponentLifeCycleEvents.processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.ComponentLifeCycleEvents", 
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

### events_containers.components.life_cycle.events.ComponentLifeCycleEvents.processAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.ComponentLifeCycleEvents", 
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

### events_containers.components.life_cycle.events.ComponentLifeCycleEvents.processComponentAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.ComponentLifeCycleEvents", 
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

### events_containers.components.life_cycle.events.ComponentLifeCycleEvents.processParamsCollected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.ComponentLifeCycleEvents", 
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

### events_containers.components.life_cycle.events.ComponentLifeCycleEventsDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_EVENTS_DEBUG_PREFIX", 
    "onComponentDestroyed"
  ], 
  "bases": [
    "events_containers.components.common.events.ClientComponentEventsDebugger"
  ]
}

### events_containers.components.life_cycle.events.ComponentLifeCycleEventsDebugger.onComponentDestroyed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.ComponentLifeCycleEventsDebugger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/events.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic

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

### events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic.processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic", 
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

### events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic.processAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic", 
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

### events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic.processComponentAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic", 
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

### events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic.processParamsCollected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- events_containers.components.life_cycle.events.ClientComponentEventsDebugger — DECLARES_METHOD → events_containers.components.life_cycle.events.ClientComponentEventsDebugger._getDebugPrefix (Runtime class dictionary)
- events_containers.components.life_cycle.events.ClientComponentEventsDebugger — INHERITS → events_containers.common.containers.events.ClientEventsContainerDebugger (Runtime class __bases__)
- events_containers.components.life_cycle.events.ClientEventsContainer — DECLARES_METHOD → events_containers.components.life_cycle.events.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- events_containers.components.life_cycle.events.ClientEventsContainer — DECLARES_METHOD → events_containers.components.life_cycle.events.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- events_containers.components.life_cycle.events.ClientEventsContainer — DECLARES_METHOD → events_containers.components.life_cycle.events.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- events_containers.components.life_cycle.events.ClientEventsContainer — DECLARES_METHOD → events_containers.components.life_cycle.events.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- events_containers.components.life_cycle.events.ClientEventsContainer — DECLARES_PROPERTY → events_containers.components.life_cycle.events.ClientEventsContainer.hasListeners (Runtime property descriptor)
- events_containers.components.life_cycle.events.ClientEventsContainer — INHERITS → events_container.EventsContainer (Runtime class __bases__)
- events_containers.components.life_cycle.events.ClientEventsContainer — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- events_containers.components.life_cycle.events.ComponentLifeCycleEventsDebugger — DECLARES_METHOD → events_containers.components.life_cycle.events.ComponentLifeCycleEventsDebugger.onComponentDestroyed (Runtime class dictionary)
- events_containers.components.life_cycle.events.ComponentLifeCycleEventsDebugger — INHERITS → events_containers.components.common.events.ClientComponentEventsDebugger (Runtime class __bases__)
- events_containers.components.life_cycle.events.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.events.ComponentLifeCycleEvents._ComponentLifeCycleEvents__lateAppearanceReady (Runtime class dictionary)
- events_containers.components.life_cycle.events.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.events.ComponentLifeCycleEvents._ComponentLifeCycleEvents__lateParamsCollected (Runtime class dictionary)
- events_containers.components.life_cycle.events.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.events.ComponentLifeCycleEvents._createEventsDebugger (Runtime class dictionary)
- events_containers.components.life_cycle.events.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.events.ComponentLifeCycleEvents._getComponent (Runtime class dictionary)
- events_containers.components.life_cycle.events.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.events.ComponentLifeCycleEvents.destroy (Runtime class dictionary)
- events_containers.components.life_cycle.events.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.events.ComponentLifeCycleEvents.lateSubscribe (Runtime class dictionary)
- events_containers.components.life_cycle.events.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.events.ComponentLifeCycleEvents.processAppearanceReady (Runtime class dictionary)
- events_containers.components.life_cycle.events.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.events.ComponentLifeCycleEvents.processAppearanceReset (Runtime class dictionary)
- events_containers.components.life_cycle.events.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.events.ComponentLifeCycleEvents.processComponentAvatarReady (Runtime class dictionary)
- events_containers.components.life_cycle.events.ComponentLifeCycleEvents — DECLARES_METHOD → events_containers.components.life_cycle.events.ComponentLifeCycleEvents.processParamsCollected (Runtime class dictionary)
- events_containers.components.life_cycle.events.ComponentLifeCycleEvents — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- events_containers.components.life_cycle.events.ComponentLifeCycleEvents — INHERITS → events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic (Runtime class __bases__)
- events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic — DECLARES_METHOD → events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic.processAppearanceReady (Runtime class dictionary)
- events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic — DECLARES_METHOD → events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic.processAppearanceReset (Runtime class dictionary)
- events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic — DECLARES_METHOD → events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic.processComponentAvatarReady (Runtime class dictionary)
- events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic — DECLARES_METHOD → events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic.processParamsCollected (Runtime class dictionary)
- events_containers.components.life_cycle.events.IComponentLifeCycleEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- events_containers.components.life_cycle.events — IMPORTS → typing (Runtime module namespace reference)
- events_containers.components.life_cycle.events — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:36Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 30 relationships.
