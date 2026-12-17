# websocket.client runtime API

- Module: websocket.client
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:54Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### websocket.client

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "Client", 
    "ConnectionStatus", 
    "Event", 
    "Listener", 
    "OpCode", 
    "_BACK_OFF_EXP_RANDOM_FACTOR", 
    "_BACK_OFF_MAX_DELAY", 
    "_BACK_OFF_MIN_DELAY", 
    "_BACK_OFF_MODIFIER", 
    "_Reconnection", 
    "_logger", 
    "_websocket", 
    "absolute_import", 
    "backoff", 
    "logging", 
    "typing"
  ]
}

### websocket.client.Client

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_Client__clearReconnection", 
    "_Client__impl", 
    "_Client__isReadyToDestroy", 
    "_Client__reconnection", 
    "close", 
    "isReadyToDestroy", 
    "listener", 
    "open", 
    "raw", 
    "sendBinary", 
    "sendText", 
    "status", 
    "terminate", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### websocket.client.Client._Client__clearReconnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client.Client", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client.Client.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client.Client", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client.Client.isReadyToDestroy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.client.Client"
}

### websocket.client.Client.listener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.client.Client"
}

### websocket.client.Client.open

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client.Client", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "reconnect"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client.Client.raw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.client.Client"
}

### websocket.client.Client.sendBinary

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client.Client", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client.Client.sendText

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client.Client", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client.Client.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.client.Client"
}

### websocket.client.Client.terminate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client.Client", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client.Client.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.client.Client"
}

### websocket.client.ConnectionStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Closed", 
    "Closing", 
    "Failed", 
    "Opened", 
    "Opening", 
    "Undefined", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### websocket.client.Listener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_Listener__em", 
    "_cOnClosed", 
    "_cOnFailed", 
    "_cOnMessage", 
    "_cOnOpened", 
    "clear", 
    "onClosed", 
    "onFailed", 
    "onMessage", 
    "onOpened"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### websocket.client.Listener._cOnClosed

- Kind: method
- Signature: (self, server, code, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client.Listener", 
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
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client.Listener._cOnFailed

- Kind: method
- Signature: (self, server, code, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client.Listener", 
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
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client.Listener._cOnMessage

- Kind: method
- Signature: (self, code, payload)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client.Listener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "payload"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client.Listener._cOnOpened

- Kind: method
- Signature: (self, server)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client.Listener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "server"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client.Listener.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client.Listener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client.OpCode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "Binary", 
    "Close", 
    "Continuation", 
    "ControlRsvb", 
    "ControlRsvc", 
    "ControlRsvd", 
    "ControlRsve", 
    "ControlRsvf", 
    "Ping", 
    "Pong", 
    "Rsv3", 
    "Rsv4", 
    "Rsv5", 
    "Rsv6", 
    "Rsv7", 
    "Text", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### websocket.client._BACK_OFF_EXP_RANDOM_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### websocket.client._BACK_OFF_MAX_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### websocket.client._BACK_OFF_MIN_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### websocket.client._BACK_OFF_MODIFIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### websocket.client._Reconnection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Reconnection__callbackID", 
    "_Reconnection__client", 
    "_Reconnection__doNextOpen", 
    "_Reconnection__expBackOff", 
    "_Reconnection__onClosed", 
    "_Reconnection__onFailed", 
    "_Reconnection__onOpened", 
    "clear", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### websocket.client._Reconnection._Reconnection__doNextOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client._Reconnection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client._Reconnection._Reconnection__onClosed

- Kind: method
- Signature: (self, server, code, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client._Reconnection", 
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
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client._Reconnection._Reconnection__onFailed

- Kind: method
- Signature: (self, server, code, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client._Reconnection", 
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
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client._Reconnection._Reconnection__onOpened

- Kind: method
- Signature: (self, server)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client._Reconnection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "server"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client._Reconnection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client._Reconnection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client._Reconnection.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.client._Reconnection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/websocket/client.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### websocket.client._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- websocket.client.Client — DECLARES_METHOD → websocket.client.Client._Client__clearReconnection (Runtime class dictionary)
- websocket.client.Client — DECLARES_METHOD → websocket.client.Client.close (Runtime class dictionary)
- websocket.client.Client — DECLARES_METHOD → websocket.client.Client.open (Runtime class dictionary)
- websocket.client.Client — DECLARES_METHOD → websocket.client.Client.sendBinary (Runtime class dictionary)
- websocket.client.Client — DECLARES_METHOD → websocket.client.Client.sendText (Runtime class dictionary)
- websocket.client.Client — DECLARES_METHOD → websocket.client.Client.terminate (Runtime class dictionary)
- websocket.client.Client — DECLARES_PROPERTY → websocket.client.Client.isReadyToDestroy (Runtime property descriptor)
- websocket.client.Client — DECLARES_PROPERTY → websocket.client.Client.listener (Runtime property descriptor)
- websocket.client.Client — DECLARES_PROPERTY → websocket.client.Client.raw (Runtime property descriptor)
- websocket.client.Client — DECLARES_PROPERTY → websocket.client.Client.status (Runtime property descriptor)
- websocket.client.Client — DECLARES_PROPERTY → websocket.client.Client.url (Runtime property descriptor)
- websocket.client.Client — INHERITS → __builtin__.object (Runtime class __bases__)
- websocket.client.ConnectionStatus — INHERITS → enum.Enum (Runtime class __bases__)
- websocket.client.Listener — DECLARES_METHOD → websocket.client.Listener._cOnClosed (Runtime class dictionary)
- websocket.client.Listener — DECLARES_METHOD → websocket.client.Listener._cOnFailed (Runtime class dictionary)
- websocket.client.Listener — DECLARES_METHOD → websocket.client.Listener._cOnMessage (Runtime class dictionary)
- websocket.client.Listener — DECLARES_METHOD → websocket.client.Listener._cOnOpened (Runtime class dictionary)
- websocket.client.Listener — DECLARES_METHOD → websocket.client.Listener.clear (Runtime class dictionary)
- websocket.client.Listener — INHERITS → __builtin__.object (Runtime class __bases__)
- websocket.client.OpCode — INHERITS → enum.Enum (Runtime class __bases__)
- websocket.client._Reconnection — DECLARES_METHOD → websocket.client._Reconnection._Reconnection__doNextOpen (Runtime class dictionary)
- websocket.client._Reconnection — DECLARES_METHOD → websocket.client._Reconnection._Reconnection__onClosed (Runtime class dictionary)
- websocket.client._Reconnection — DECLARES_METHOD → websocket.client._Reconnection._Reconnection__onFailed (Runtime class dictionary)
- websocket.client._Reconnection — DECLARES_METHOD → websocket.client._Reconnection._Reconnection__onOpened (Runtime class dictionary)
- websocket.client._Reconnection — DECLARES_METHOD → websocket.client._Reconnection.clear (Runtime class dictionary)
- websocket.client._Reconnection — DECLARES_METHOD → websocket.client._Reconnection.init (Runtime class dictionary)
- websocket.client._Reconnection — INHERITS → __builtin__.object (Runtime class __bases__)
- websocket.client — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- websocket.client — IMPORTS → BigWorld (Runtime module namespace reference)
- websocket.client — IMPORTS → Event (Runtime module namespace reference)
- websocket.client — IMPORTS → _websocket (Runtime module namespace reference)
- websocket.client — IMPORTS → gui.shared.utils.backoff (Runtime module namespace reference)
- websocket.client — IMPORTS → logging (Runtime module namespace reference)
- websocket.client — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:54Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 34 relationships.
