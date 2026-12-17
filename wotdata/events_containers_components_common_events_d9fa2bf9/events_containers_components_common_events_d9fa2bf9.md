# events_containers.components.common.events runtime API

- Module: events_containers.components.common.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:36Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### events_containers.components.common.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ClientComponentEventsDebugger", 
    "ClientEventsContainerDebugger", 
    "absolute_import", 
    "weakref"
  ]
}

### events_containers.components.common.events.ClientComponentEventsDebugger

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

### events_containers.components.common.events.ClientComponentEventsDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.common.events.ClientComponentEventsDebugger", 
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

### events_containers.components.common.events.ClientEventsContainerDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_getDebugPrefix", 
    "_shouldHandle"
  ], 
  "bases": [
    "events_debugger.EventsDebugger"
  ]
}

### events_containers.components.common.events.ClientEventsContainerDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.common.events.ClientEventsContainerDebugger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.components.common.events.ClientEventsContainerDebugger._shouldHandle

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.common.events.ClientEventsContainerDebugger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 48, 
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

- events_containers.components.common.events.ClientComponentEventsDebugger — DECLARES_METHOD → events_containers.components.common.events.ClientComponentEventsDebugger._getDebugPrefix (Runtime class dictionary)
- events_containers.components.common.events.ClientComponentEventsDebugger — INHERITS → events_containers.common.containers.events.ClientEventsContainerDebugger (Runtime class __bases__)
- events_containers.components.common.events.ClientEventsContainerDebugger — DECLARES_METHOD → events_containers.components.common.events.ClientEventsContainerDebugger._getDebugPrefix (Runtime class dictionary)
- events_containers.components.common.events.ClientEventsContainerDebugger — DECLARES_METHOD → events_containers.components.common.events.ClientEventsContainerDebugger._shouldHandle (Runtime class dictionary)
- events_containers.components.common.events.ClientEventsContainerDebugger — INHERITS → events_debugger.EventsDebugger (Runtime class __bases__)
- events_containers.components.common.events — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:36Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
