# fun_random.gui.shared runtime API

- Module: fun_random.gui.shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:18Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### fun_random.gui.shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EventBus", 
    "absolute_import", 
    "event_dispatcher", 
    "events", 
    "fun_system_factory", 
    "g_funEventBus", 
    "gui_items"
  ]
}

### fun_random.gui.shared.EventBus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_EventBus__handlers", 
    "_EventBus__restrictions", 
    "_EventBus__verify", 
    "_EventBus__verifyAsyncProcess", 
    "addListener", 
    "addRestriction", 
    "clear", 
    "handleEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.shared.EventBus._EventBus__verify

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.EventBus", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.shared.EventBus._EventBus__verifyAsyncProcess

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.EventBus", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.shared.EventBus.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.EventBus", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/shared/event_bus.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.EventBus.addRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.EventBus", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/shared/event_bus.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.EventBus.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.EventBus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_bus.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.EventBus.handleEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.EventBus", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.shared.EventBus.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.EventBus", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/event_bus.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.EventBus.removeRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.EventBus", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/event_bus.py", 
    "first_line": 115, 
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

- fun_random.gui.shared.EventBus — DECLARES_METHOD → fun_random.gui.shared.EventBus._EventBus__verify (Runtime class dictionary)
- fun_random.gui.shared.EventBus — DECLARES_METHOD → fun_random.gui.shared.EventBus._EventBus__verifyAsyncProcess (Runtime class dictionary)
- fun_random.gui.shared.EventBus — DECLARES_METHOD → fun_random.gui.shared.EventBus.addListener (Runtime class dictionary)
- fun_random.gui.shared.EventBus — DECLARES_METHOD → fun_random.gui.shared.EventBus.addRestriction (Runtime class dictionary)
- fun_random.gui.shared.EventBus — DECLARES_METHOD → fun_random.gui.shared.EventBus.clear (Runtime class dictionary)
- fun_random.gui.shared.EventBus — DECLARES_METHOD → fun_random.gui.shared.EventBus.handleEvent (Runtime class dictionary)
- fun_random.gui.shared.EventBus — DECLARES_METHOD → fun_random.gui.shared.EventBus.removeListener (Runtime class dictionary)
- fun_random.gui.shared.EventBus — DECLARES_METHOD → fun_random.gui.shared.EventBus.removeRestriction (Runtime class dictionary)
- fun_random.gui.shared.EventBus — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.shared — IMPORTS → fun_random.gui.shared.event_dispatcher (Runtime module namespace reference)
- fun_random.gui.shared — IMPORTS → fun_random.gui.shared.events (Runtime module namespace reference)
- fun_random.gui.shared — IMPORTS → fun_random.gui.shared.fun_system_factory (Runtime module namespace reference)
- fun_random.gui.shared — IMPORTS → fun_random.gui.shared.gui_items (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:18Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 13 relationships.
