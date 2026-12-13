# gui.login.social_networks.DataServer runtime API

- Module: gui.login.social_networks.DataServer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:23Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.login.social_networks.DataServer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AES", 
    "Counter", 
    "DataServer", 
    "EncryptingDataServer", 
    "EncryptingThreadedDataServer", 
    "Event", 
    "HttpServer", 
    "LOG_DEBUG", 
    "RequestHandler", 
    "ThreadedDataServer", 
    "ThreadingMixIn", 
    "base64compat", 
    "hashlib", 
    "os"
  ]
}

### gui.login.social_networks.DataServer.DataServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_logStatus", 
    "keepData"
  ], 
  "bases": [
    "standalone.login.HttpServer.HttpServer"
  ]
}

### gui.login.social_networks.DataServer.DataServer._logStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.DataServer.DataServer"
}

### gui.login.social_networks.DataServer.DataServer.keepData

- Kind: method
- Signature: (self, token, spaID, socialNetwork)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.DataServer.DataServer"
}

### gui.login.social_networks.DataServer.EncryptingDataServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "keepData", 
    "tokenSecret"
  ], 
  "bases": [
    "gui.login.social_networks.DataServer.DataServer"
  ]
}

### gui.login.social_networks.DataServer.EncryptingDataServer.keepData

- Kind: method
- Signature: (self, token, spaID, socialNetwork)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.DataServer.EncryptingDataServer"
}

### gui.login.social_networks.DataServer.EncryptingDataServer.tokenSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.DataServer.EncryptingDataServer"
}

### gui.login.social_networks.DataServer.EncryptingThreadedDataServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ThreadingMixIn", 
    "gui.login.social_networks.DataServer.EncryptingDataServer"
  ]
}

### gui.login.social_networks.DataServer.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.login.social_networks.DataServer.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.DataServer.Event"
}

### gui.login.social_networks.DataServer.HttpServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.login.social_networks.DataServer.HttpServer._HttpServer__setStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.DataServer.HttpServer"
}

### gui.login.social_networks.DataServer.HttpServer._logStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.DataServer.HttpServer"
}

### gui.login.social_networks.DataServer.HttpServer.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.DataServer.HttpServer"
}

### gui.login.social_networks.DataServer.HttpServer.start_listening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.DataServer.HttpServer"
}

### gui.login.social_networks.DataServer.HttpServer.stop_listening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.DataServer.HttpServer"
}

### gui.login.social_networks.DataServer.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.login.social_networks.DataServer.RequestHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_RequestHandler__fetchParams", 
    "do_GET", 
    "log_request", 
    "onLogin", 
    "onLoginWithRedirect"
  ], 
  "bases": [
    "BaseHTTPServer.BaseHTTPRequestHandler"
  ]
}

### gui.login.social_networks.DataServer.RequestHandler._RequestHandler__fetchParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.DataServer.RequestHandler"
}

### gui.login.social_networks.DataServer.RequestHandler.do_GET

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.DataServer.RequestHandler"
}

### gui.login.social_networks.DataServer.RequestHandler.log_request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.DataServer.RequestHandler"
}

### gui.login.social_networks.DataServer.RequestHandler.onLogin

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.DataServer.RequestHandler"
}

### gui.login.social_networks.DataServer.RequestHandler.onLoginWithRedirect

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.DataServer.RequestHandler"
}

### gui.login.social_networks.DataServer.ThreadedDataServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ThreadingMixIn", 
    "gui.login.social_networks.DataServer.DataServer"
  ]
}

### gui.login.social_networks.DataServer.ThreadingMixIn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "daemon_threads", 
    "process_request", 
    "process_request_thread"
  ], 
  "bases": []
}

### gui.login.social_networks.DataServer.ThreadingMixIn.process_request

- Kind: method
- Signature: (self, request, client_address)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.DataServer.ThreadingMixIn"
}

### gui.login.social_networks.DataServer.ThreadingMixIn.process_request_thread

- Kind: method
- Signature: (self, request, client_address)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.DataServer.ThreadingMixIn"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.login.social_networks.DataServer.DataServer — DECLARES_METHOD → gui.login.social_networks.DataServer.DataServer._logStatus (Runtime class dictionary)
- gui.login.social_networks.DataServer.DataServer — DECLARES_METHOD → gui.login.social_networks.DataServer.DataServer.keepData (Runtime class dictionary)
- gui.login.social_networks.DataServer.DataServer — INHERITS → standalone.login.HttpServer.HttpServer (Runtime class __bases__)
- gui.login.social_networks.DataServer.EncryptingDataServer — DECLARES_METHOD → gui.login.social_networks.DataServer.EncryptingDataServer.keepData (Runtime class dictionary)
- gui.login.social_networks.DataServer.EncryptingDataServer — DECLARES_PROPERTY → gui.login.social_networks.DataServer.EncryptingDataServer.tokenSecret (Runtime property descriptor)
- gui.login.social_networks.DataServer.EncryptingDataServer — INHERITS → gui.login.social_networks.DataServer.DataServer (Runtime class __bases__)
- gui.login.social_networks.DataServer.EncryptingThreadedDataServer — INHERITS → SocketServer.ThreadingMixIn (Runtime class __bases__)
- gui.login.social_networks.DataServer.EncryptingThreadedDataServer — INHERITS → gui.login.social_networks.DataServer.EncryptingDataServer (Runtime class __bases__)
- gui.login.social_networks.DataServer.Event — DECLARES_METHOD → gui.login.social_networks.DataServer.Event.clear (Runtime class dictionary)
- gui.login.social_networks.DataServer.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.login.social_networks.DataServer.HttpServer — DECLARES_METHOD → gui.login.social_networks.DataServer.HttpServer._HttpServer__setStatus (Runtime class dictionary)
- gui.login.social_networks.DataServer.HttpServer — DECLARES_METHOD → gui.login.social_networks.DataServer.HttpServer._logStatus (Runtime class dictionary)
- gui.login.social_networks.DataServer.HttpServer — DECLARES_METHOD → gui.login.social_networks.DataServer.HttpServer.start_listening (Runtime class dictionary)
- gui.login.social_networks.DataServer.HttpServer — DECLARES_METHOD → gui.login.social_networks.DataServer.HttpServer.stop_listening (Runtime class dictionary)
- gui.login.social_networks.DataServer.HttpServer — DECLARES_PROPERTY → gui.login.social_networks.DataServer.HttpServer.name (Runtime property descriptor)
- gui.login.social_networks.DataServer.HttpServer — INHERITS → BaseHTTPServer.HTTPServer (Runtime class __bases__)
- gui.login.social_networks.DataServer.RequestHandler — DECLARES_METHOD → gui.login.social_networks.DataServer.RequestHandler._RequestHandler__fetchParams (Runtime class dictionary)
- gui.login.social_networks.DataServer.RequestHandler — DECLARES_METHOD → gui.login.social_networks.DataServer.RequestHandler.do_GET (Runtime class dictionary)
- gui.login.social_networks.DataServer.RequestHandler — DECLARES_METHOD → gui.login.social_networks.DataServer.RequestHandler.log_request (Runtime class dictionary)
- gui.login.social_networks.DataServer.RequestHandler — DECLARES_METHOD → gui.login.social_networks.DataServer.RequestHandler.onLogin (Runtime class dictionary)
- gui.login.social_networks.DataServer.RequestHandler — DECLARES_METHOD → gui.login.social_networks.DataServer.RequestHandler.onLoginWithRedirect (Runtime class dictionary)
- gui.login.social_networks.DataServer.RequestHandler — INHERITS → BaseHTTPServer.BaseHTTPRequestHandler (Runtime class __bases__)
- gui.login.social_networks.DataServer.ThreadedDataServer — INHERITS → SocketServer.ThreadingMixIn (Runtime class __bases__)
- gui.login.social_networks.DataServer.ThreadedDataServer — INHERITS → gui.login.social_networks.DataServer.DataServer (Runtime class __bases__)
- gui.login.social_networks.DataServer.ThreadingMixIn — DECLARES_METHOD → gui.login.social_networks.DataServer.ThreadingMixIn.process_request (Runtime class dictionary)
- gui.login.social_networks.DataServer.ThreadingMixIn — DECLARES_METHOD → gui.login.social_networks.DataServer.ThreadingMixIn.process_request_thread (Runtime class dictionary)
- gui.login.social_networks.DataServer — IMPORTS → Crypto.Cipher.AES (Runtime module namespace reference)
- gui.login.social_networks.DataServer — IMPORTS → Crypto.Util.Counter (Runtime module namespace reference)
- gui.login.social_networks.DataServer — IMPORTS → hashlib (Runtime module namespace reference)
- gui.login.social_networks.DataServer — IMPORTS → os (Runtime module namespace reference)
- gui.login.social_networks.DataServer — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:23Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 31 relationships.
