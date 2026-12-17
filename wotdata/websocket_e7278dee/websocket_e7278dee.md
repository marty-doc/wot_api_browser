# _websocket runtime API

- Module: _websocket
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:56Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### _websocket

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "PyClient"
  ]
}

### _websocket.PyClient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "close", 
    "listener", 
    "open", 
    "send", 
    "status", 
    "terminate", 
    "url"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### _websocket.PyClient.close

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

close(self: _websocket.PyClient) -> None


Attributes JSON:
{
  "owner_class": "_websocket.PyClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "close(self: _websocket.PyClient) -> None\n", 
    "kind": "native_callable"
  }
}

### _websocket.PyClient.listener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_websocket.PyClient"
}

### _websocket.PyClient.open

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

open(self: _websocket.PyClient, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_websocket.PyClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "open(self: _websocket.PyClient, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _websocket.PyClient.send

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

send(self: _websocket.PyClient, arg0: int, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "_websocket.PyClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "send(self: _websocket.PyClient, arg0: int, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### _websocket.PyClient.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_websocket.PyClient"
}

### _websocket.PyClient.terminate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

terminate(self: _websocket.PyClient) -> None


Attributes JSON:
{
  "owner_class": "_websocket.PyClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "terminate(self: _websocket.PyClient) -> None\n", 
    "kind": "native_callable"
  }
}

### _websocket.PyClient.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_websocket.PyClient"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- _websocket.PyClient — DECLARES_METHOD → _websocket.PyClient.close (Runtime class dictionary)
- _websocket.PyClient — DECLARES_METHOD → _websocket.PyClient.open (Runtime class dictionary)
- _websocket.PyClient — DECLARES_METHOD → _websocket.PyClient.send (Runtime class dictionary)
- _websocket.PyClient — DECLARES_METHOD → _websocket.PyClient.terminate (Runtime class dictionary)
- _websocket.PyClient — DECLARES_PROPERTY → _websocket.PyClient.listener (Runtime property descriptor)
- _websocket.PyClient — DECLARES_PROPERTY → _websocket.PyClient.status (Runtime property descriptor)
- _websocket.PyClient — DECLARES_PROPERTY → _websocket.PyClient.url (Runtime property descriptor)
- _websocket.PyClient — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:56Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
