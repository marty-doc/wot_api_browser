# websocket runtime API

- Module: websocket
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:53Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### websocket

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Client", 
    "ConnectionStatus", 
    "Listener", 
    "OpCode", 
    "absolute_import", 
    "client", 
    "constants"
  ]
}

### websocket.Client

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

### websocket.Client._Client__clearReconnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.Client", 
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

### websocket.Client.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.Client", 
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

### websocket.Client.isReadyToDestroy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.Client"
}

### websocket.Client.listener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.Client"
}

### websocket.Client.open

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.Client", 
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

### websocket.Client.raw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.Client"
}

### websocket.Client.sendBinary

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.Client", 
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

### websocket.Client.sendText

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.Client", 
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

### websocket.Client.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.Client"
}

### websocket.Client.terminate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.Client", 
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

### websocket.Client.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.Client"
}

### websocket.ConnectionStatus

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

### websocket.Listener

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

### websocket.Listener._cOnClosed

- Kind: method
- Signature: (self, server, code, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.Listener", 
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

### websocket.Listener._cOnFailed

- Kind: method
- Signature: (self, server, code, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.Listener", 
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

### websocket.Listener._cOnMessage

- Kind: method
- Signature: (self, code, payload)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.Listener", 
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

### websocket.Listener._cOnOpened

- Kind: method
- Signature: (self, server)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.Listener", 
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

### websocket.Listener.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.Listener", 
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

### websocket.OpCode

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- websocket.Client — DECLARES_METHOD → websocket.Client._Client__clearReconnection (Runtime class dictionary)
- websocket.Client — DECLARES_METHOD → websocket.Client.close (Runtime class dictionary)
- websocket.Client — DECLARES_METHOD → websocket.Client.open (Runtime class dictionary)
- websocket.Client — DECLARES_METHOD → websocket.Client.sendBinary (Runtime class dictionary)
- websocket.Client — DECLARES_METHOD → websocket.Client.sendText (Runtime class dictionary)
- websocket.Client — DECLARES_METHOD → websocket.Client.terminate (Runtime class dictionary)
- websocket.Client — DECLARES_PROPERTY → websocket.Client.isReadyToDestroy (Runtime property descriptor)
- websocket.Client — DECLARES_PROPERTY → websocket.Client.listener (Runtime property descriptor)
- websocket.Client — DECLARES_PROPERTY → websocket.Client.raw (Runtime property descriptor)
- websocket.Client — DECLARES_PROPERTY → websocket.Client.status (Runtime property descriptor)
- websocket.Client — DECLARES_PROPERTY → websocket.Client.url (Runtime property descriptor)
- websocket.Client — INHERITS → __builtin__.object (Runtime class __bases__)
- websocket.ConnectionStatus — INHERITS → enum.Enum (Runtime class __bases__)
- websocket.Listener — DECLARES_METHOD → websocket.Listener._cOnClosed (Runtime class dictionary)
- websocket.Listener — DECLARES_METHOD → websocket.Listener._cOnFailed (Runtime class dictionary)
- websocket.Listener — DECLARES_METHOD → websocket.Listener._cOnMessage (Runtime class dictionary)
- websocket.Listener — DECLARES_METHOD → websocket.Listener._cOnOpened (Runtime class dictionary)
- websocket.Listener — DECLARES_METHOD → websocket.Listener.clear (Runtime class dictionary)
- websocket.Listener — INHERITS → __builtin__.object (Runtime class __bases__)
- websocket.OpCode — INHERITS → enum.Enum (Runtime class __bases__)
- websocket — IMPORTS → websocket.client (Runtime module namespace reference)
- websocket — IMPORTS → websocket.constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:53Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 22 relationships.
