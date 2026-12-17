# standalone.login runtime API

- Module: standalone.login
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:50Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### standalone.login

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HttpServer", 
    "absolute_import"
  ]
}

### standalone.login.HttpServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_HttpServer__BIND_ADDRESS", 
    "_HttpServer__PORTS_POOL", 
    "_HttpServer__setStatus", 
    "_logStatus", 
    "allow_reuse_address", 
    "name", 
    "start_listening", 
    "stop_listening"
  ], 
  "bases": [
    "BaseHTTPServer.HTTPServer"
  ]
}

### standalone.login.HttpServer._HttpServer__setStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/standalone/login/HttpServer.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer._logStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/standalone/login/HttpServer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "standalone.login.HttpServer"
}

### standalone.login.HttpServer.start_listening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/standalone/login/HttpServer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.stop_listening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/standalone/login/HttpServer.py", 
    "first_line": 77, 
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

- standalone.login.HttpServer — DECLARES_METHOD → standalone.login.HttpServer._HttpServer__setStatus (Runtime class dictionary)
- standalone.login.HttpServer — DECLARES_METHOD → standalone.login.HttpServer._logStatus (Runtime class dictionary)
- standalone.login.HttpServer — DECLARES_METHOD → standalone.login.HttpServer.start_listening (Runtime class dictionary)
- standalone.login.HttpServer — DECLARES_METHOD → standalone.login.HttpServer.stop_listening (Runtime class dictionary)
- standalone.login.HttpServer — DECLARES_PROPERTY → standalone.login.HttpServer.name (Runtime property descriptor)
- standalone.login.HttpServer — INHERITS → BaseHTTPServer.HTTPServer (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:50Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
