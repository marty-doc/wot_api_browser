# gui.impl.lobby.gf_notifications.cache runtime API

- Module: gui.impl.lobby.gf_notifications.cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:57Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.impl.lobby.gf_notifications.cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GFNotificationsCache", 
    "IGFNotificationsCache", 
    "getCache", 
    "singleton", 
    "typing"
  ]
}

### gui.impl.lobby.gf_notifications.cache.GFNotificationsCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GFNotificationsCache__data", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.impl.lobby.gf_notifications.cache.GFNotificationsCache"
}

### gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_IGFNotificationsCache__data", 
    "clear", 
    "getPayload", 
    "setPayload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/cache.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache.getPayload

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/cache.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache.setPayload

- Kind: method
- Signature: (self, id, payload)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "id", 
      "payload"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/cache.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.gf_notifications.cache.getCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/cache.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.gf_notifications.cache.singleton

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 127, 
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

- gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache — DECLARES_METHOD → gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache.clear (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache — DECLARES_METHOD → gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache.getPayload (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache — DECLARES_METHOD → gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache.setPayload (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.cache — EXPOSES_RUNTIME_INSTANCE → gui.impl.lobby.gf_notifications.cache.GFNotificationsCache (Instance found in module global namespace)
- gui.impl.lobby.gf_notifications.cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:57Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 6 relationships.
