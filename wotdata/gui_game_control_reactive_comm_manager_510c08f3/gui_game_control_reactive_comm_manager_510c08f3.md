# gui.game_control.reactive_comm.manager runtime API

- Module: gui.game_control.reactive_comm.manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:46Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.game_control.reactive_comm.manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "ChannelsManager", 
    "_ce", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "deque", 
    "lfilter", 
    "logging", 
    "packer", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "websocket", 
    "wg_async"
  ]
}

### gui.game_control.reactive_comm.manager.ChannelsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_ChannelsManager__callbackIDs", 
    "_ChannelsManager__cancelUnsubscribeCallback", 
    "_ChannelsManager__channels", 
    "_ChannelsManager__cids", 
    "_ChannelsManager__client", 
    "_ChannelsManager__eventsSender", 
    "_ChannelsManager__handleMessageReceived", 
    "_ChannelsManager__handleStatusReceived", 
    "_ChannelsManager__onWebsocketClosed", 
    "_ChannelsManager__onWebsocketMessage", 
    "_ChannelsManager__onWebsocketOpened", 
    "_ChannelsManager__pending", 
    "_ChannelsManager__setUnsubscribeCallback", 
    "_ChannelsManager__tryToCreateClient", 
    "_ChannelsManager__tryToDestroyClient", 
    "_ChannelsManager__tryToTriggerEvents", 
    "_ChannelsManager__tryToTriggerEventsByChannel", 
    "_ChannelsManager__url", 
    "client", 
    "destroy", 
    "flush", 
    "getChannelHistory", 
    "getChannelStatus", 
    "getLastMessage", 
    "migrate", 
    "subscribe", 
    "unsubscribe", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__cancelUnsubscribeCallback

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__handleMessageReceived

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__handleStatusReceived

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__onWebsocketClosed

- Kind: method
- Signature: (self, server, code, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "server", 
      "code", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__onWebsocketMessage

- Kind: method
- Signature: (self, code, payload)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "payload"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__onWebsocketOpened

- Kind: method
- Signature: (self, server)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "server"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__setUnsubscribeCallback

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__tryToCreateClient

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__tryToDestroyClient

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__tryToTriggerEvents

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__tryToTriggerEventsByChannel

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager.client

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

### gui.game_control.reactive_comm.manager.ChannelsManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager.getChannelHistory

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager.getChannelStatus

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager.getLastMessage

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager.migrate

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager.subscribe

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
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

### gui.game_control.reactive_comm.manager.ChannelsManager.unsubscribe

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.manager.ChannelsManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.manager.ChannelsManager"
}

### gui.game_control.reactive_comm.manager._logger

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

### gui.game_control.reactive_comm.manager.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.reactive_comm.manager.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "filter(function or None, iterable) -> list, string or tuple\n\nReturn a sequence yielding those items of iterable for which function(item)\nis true. If function is None, return the items that are true.\nIf iterable is a string or a tuple, the result also has that type; otherwise\nit is always a list.", 
    "kind": "native_callable"
  }
}

### gui.game_control.reactive_comm.manager.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.reactive_comm.manager.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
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

- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__cancelUnsubscribeCallback (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__handleMessageReceived (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__handleStatusReceived (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__onWebsocketClosed (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__onWebsocketMessage (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__onWebsocketOpened (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__setUnsubscribeCallback (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__tryToCreateClient (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__tryToDestroyClient (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__tryToTriggerEvents (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager._ChannelsManager__tryToTriggerEventsByChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager.destroy (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager.flush (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager.getChannelHistory (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager.getChannelStatus (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager.getLastMessage (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager.migrate (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager.subscribe (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.manager.ChannelsManager.unsubscribe (Runtime class dictionary)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_PROPERTY → gui.game_control.reactive_comm.manager.ChannelsManager.client (Runtime property descriptor)
- gui.game_control.reactive_comm.manager.ChannelsManager — DECLARES_PROPERTY → gui.game_control.reactive_comm.manager.ChannelsManager.url (Runtime property descriptor)
- gui.game_control.reactive_comm.manager.ChannelsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.manager.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.reactive_comm.manager — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.reactive_comm.manager — IMPORTS → gui.game_control.reactive_comm.channel (Runtime module namespace reference)
- gui.game_control.reactive_comm.manager — IMPORTS → gui.game_control.reactive_comm.constants (Runtime module namespace reference)
- gui.game_control.reactive_comm.manager — IMPORTS → gui.game_control.reactive_comm.packer (Runtime module namespace reference)
- gui.game_control.reactive_comm.manager — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.reactive_comm.manager — IMPORTS → typing (Runtime module namespace reference)
- gui.game_control.reactive_comm.manager — IMPORTS → websocket (Runtime module namespace reference)
- gui.game_control.reactive_comm.manager — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:46Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 32 relationships.
