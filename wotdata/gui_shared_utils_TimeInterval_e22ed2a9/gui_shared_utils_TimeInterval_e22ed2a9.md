# gui.shared.utils.TimeInterval runtime API

- Module: gui.shared.utils.TimeInterval
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:54Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.shared.utils.TimeInterval

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "SafeEvent", 
    "TimeInterval", 
    "TimeIntervalEvent", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing", 
    "weakref"
  ]
}

### gui.shared.utils.TimeInterval.SafeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

### gui.shared.utils.TimeInterval.TimeInterval

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_TimeInterval__callbackID", 
    "_TimeInterval__interval", 
    "_TimeInterval__invoke", 
    "_TimeInterval__name", 
    "_TimeInterval__obj", 
    "isStarted", 
    "restart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.TimeInterval.TimeInterval._TimeInterval__invoke

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.TimeInterval.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.TimeInterval.TimeInterval.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.TimeInterval.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.TimeInterval.TimeInterval.restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.TimeInterval.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.TimeInterval.TimeInterval.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.TimeInterval.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.TimeInterval.TimeInterval.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.TimeInterval.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.TimeInterval.TimeIntervalEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TimeIntervalEvent__timeInterval", 
    "_timeCallback", 
    "clear", 
    "hasListeners"
  ], 
  "bases": [
    "Event.SafeEvent"
  ]
}

### gui.shared.utils.TimeInterval.TimeIntervalEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.TimeInterval.TimeIntervalEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.TimeInterval.TimeIntervalEvent.hasListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.TimeInterval.TimeIntervalEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.TimeInterval._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.TimeInterval.SafeEvent — INHERITS → Event.Event (Runtime class __bases__)
- gui.shared.utils.TimeInterval.TimeIntervalEvent — DECLARES_METHOD → gui.shared.utils.TimeInterval.TimeIntervalEvent.clear (Runtime class dictionary)
- gui.shared.utils.TimeInterval.TimeIntervalEvent — DECLARES_METHOD → gui.shared.utils.TimeInterval.TimeIntervalEvent.hasListeners (Runtime class dictionary)
- gui.shared.utils.TimeInterval.TimeIntervalEvent — INHERITS → Event.SafeEvent (Runtime class __bases__)
- gui.shared.utils.TimeInterval.TimeInterval — DECLARES_METHOD → gui.shared.utils.TimeInterval.TimeInterval._TimeInterval__invoke (Runtime class dictionary)
- gui.shared.utils.TimeInterval.TimeInterval — DECLARES_METHOD → gui.shared.utils.TimeInterval.TimeInterval.isStarted (Runtime class dictionary)
- gui.shared.utils.TimeInterval.TimeInterval — DECLARES_METHOD → gui.shared.utils.TimeInterval.TimeInterval.restart (Runtime class dictionary)
- gui.shared.utils.TimeInterval.TimeInterval — DECLARES_METHOD → gui.shared.utils.TimeInterval.TimeInterval.start (Runtime class dictionary)
- gui.shared.utils.TimeInterval.TimeInterval — DECLARES_METHOD → gui.shared.utils.TimeInterval.TimeInterval.stop (Runtime class dictionary)
- gui.shared.utils.TimeInterval.TimeInterval — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.TimeInterval — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.TimeInterval — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.TimeInterval — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.utils.TimeInterval — IMPORTS → typing (Runtime module namespace reference)
- gui.shared.utils.TimeInterval — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:54Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 15 relationships.
