# gui.platform.base.statuses.events_mgr runtime API

- Module: gui.platform.base.statuses.events_mgr
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:20Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.platform.base.statuses.events_mgr

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT_CONTEXT", 
    "Event", 
    "StatusEventsManager", 
    "StatusTypes", 
    "getWithContext", 
    "typing"
  ]
}

### gui.platform.base.statuses.events_mgr.DEFAULT_CONTEXT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.platform.base.statuses.events_mgr.StatusEventsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_get", 
    "clear", 
    "send", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.base.statuses.events_mgr.StatusEventsManager._get

- Kind: method
- Signature: (self, context, statusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.events_mgr.StatusEventsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "context", 
      "statusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/events_mgr.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.events_mgr.StatusEventsManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.events_mgr.StatusEventsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/events_mgr.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.events_mgr.StatusEventsManager.send

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.events_mgr.StatusEventsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "status", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default_ctx>"
    ], 
    "filename": "scripts/client/gui/platform/base/statuses/events_mgr.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.events_mgr.StatusEventsManager.subscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.events_mgr.StatusEventsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "statusType", 
      "handler", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default_ctx>"
    ], 
    "filename": "scripts/client/gui/platform/base/statuses/events_mgr.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.events_mgr.StatusEventsManager.unsubscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.events_mgr.StatusEventsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "statusType", 
      "handler", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default_ctx>"
    ], 
    "filename": "scripts/client/gui/platform/base/statuses/events_mgr.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.events_mgr.StatusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ADDED", 
    "ADD_NEEDED", 
    "CONFIRMATION_SENT", 
    "CONFIRMED", 
    "PROCESSING", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.platform.base.statuses.events_mgr.getWithContext

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "loggerName", 
      "instance"
    ], 
    "code_flags": 75, 
    "defaults": [
      "PRC", 
      ""
    ], 
    "filename": "scripts/client/gui/platform/base/logger.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.base.statuses.events_mgr.StatusEventsManager — DECLARES_METHOD → gui.platform.base.statuses.events_mgr.StatusEventsManager._get (Runtime class dictionary)
- gui.platform.base.statuses.events_mgr.StatusEventsManager — DECLARES_METHOD → gui.platform.base.statuses.events_mgr.StatusEventsManager.clear (Runtime class dictionary)
- gui.platform.base.statuses.events_mgr.StatusEventsManager — DECLARES_METHOD → gui.platform.base.statuses.events_mgr.StatusEventsManager.send (Runtime class dictionary)
- gui.platform.base.statuses.events_mgr.StatusEventsManager — DECLARES_METHOD → gui.platform.base.statuses.events_mgr.StatusEventsManager.subscribe (Runtime class dictionary)
- gui.platform.base.statuses.events_mgr.StatusEventsManager — DECLARES_METHOD → gui.platform.base.statuses.events_mgr.StatusEventsManager.unsubscribe (Runtime class dictionary)
- gui.platform.base.statuses.events_mgr.StatusEventsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.statuses.events_mgr.StatusTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.platform.base.statuses.events_mgr — IMPORTS → Event (Runtime module namespace reference)
- gui.platform.base.statuses.events_mgr — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:20Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
