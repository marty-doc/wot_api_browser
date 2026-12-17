# standalone.login.HttpServer runtime API

- Module: standalone.login.HttpServer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:50Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### standalone.login.HttpServer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HTTPServer", 
    "HttpServer", 
    "SocketError", 
    "Thread", 
    "absolute_import", 
    "sys"
  ]
}

### standalone.login.HttpServer.HTTPServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "allow_reuse_address", 
    "server_bind"
  ], 
  "bases": [
    "SocketServer.TCPServer"
  ]
}

### standalone.login.HttpServer.HTTPServer.server_bind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.HTTPServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.HttpServer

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

### standalone.login.HttpServer.HttpServer._HttpServer__setStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.HttpServer", 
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

### standalone.login.HttpServer.HttpServer._logStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.HttpServer", 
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

### standalone.login.HttpServer.HttpServer.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "standalone.login.HttpServer.HttpServer"
}

### standalone.login.HttpServer.HttpServer.start_listening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.HttpServer", 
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

### standalone.login.HttpServer.HttpServer.stop_listening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.HttpServer", 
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

### standalone.login.HttpServer.SocketError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.IOError"
  ]
}

### standalone.login.HttpServer.Thread

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_Thread__bootstrap", 
    "_Thread__bootstrap_inner", 
    "_Thread__delete", 
    "_Thread__exc_clear", 
    "_Thread__exc_info", 
    "_Thread__initialized", 
    "_Thread__stop", 
    "_block", 
    "_reset_internal_locks", 
    "_set_daemon", 
    "_set_ident", 
    "daemon", 
    "getName", 
    "ident", 
    "isAlive", 
    "isDaemon", 
    "is_alive", 
    "join", 
    "name", 
    "run", 
    "setDaemon", 
    "setName", 
    "start"
  ], 
  "bases": [
    "threading._Verbose"
  ]
}

### standalone.login.HttpServer.Thread._Thread__bootstrap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81939, 
    "defaults": [], 
    "filename": "scripts/common/bw_site.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.Thread._Thread__bootstrap_inner

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.Thread._Thread__delete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.Thread._Thread__exc_clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

exc_clear() -> None

Clear global information on the current exception.  Subsequent calls to
exc_info() will return (None,None,None) until another exception is raised
in the current thread or the execution stack returns to a frame where
another exception is being handled.

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "exc_clear() -> None\n\nClear global information on the current exception.  Subsequent calls to\nexc_info() will return (None,None,None) until another exception is raised\nin the current thread or the execution stack returns to a frame where\nanother exception is being handled.", 
    "kind": "native_callable"
  }
}

### standalone.login.HttpServer.Thread._Thread__exc_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

exc_info() -> (type, value, traceback)

Return information about the most recent exception caught by an except
clause in the current stack frame or in an older stack frame.

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "exc_info() -> (type, value, traceback)\n\nReturn information about the most recent exception caught by an except\nclause in the current stack frame or in an older stack frame.", 
    "kind": "native_callable"
  }
}

### standalone.login.HttpServer.Thread._Thread__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.Thread._block

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "standalone.login.HttpServer.Thread"
}

### standalone.login.HttpServer.Thread._reset_internal_locks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.Thread._set_daemon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.Thread._set_ident

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.Thread.daemon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "standalone.login.HttpServer.Thread"
}

### standalone.login.HttpServer.Thread.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 1028, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.Thread.ident

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "standalone.login.HttpServer.Thread"
}

### standalone.login.HttpServer.Thread.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.Thread.isDaemon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.Thread.is_alive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.Thread.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeout"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.Thread.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "standalone.login.HttpServer.Thread"
}

### standalone.login.HttpServer.Thread.run

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.Thread.setDaemon

- Kind: method
- Signature: (self, daemonic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "daemonic"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 1025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.Thread.setName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 1031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### standalone.login.HttpServer.Thread.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "standalone.login.HttpServer.Thread", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 717, 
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

- standalone.login.HttpServer.HTTPServer — DECLARES_METHOD → standalone.login.HttpServer.HTTPServer.server_bind (Runtime class dictionary)
- standalone.login.HttpServer.HTTPServer — INHERITS → SocketServer.TCPServer (Runtime class __bases__)
- standalone.login.HttpServer.HttpServer — DECLARES_METHOD → standalone.login.HttpServer.HttpServer._HttpServer__setStatus (Runtime class dictionary)
- standalone.login.HttpServer.HttpServer — DECLARES_METHOD → standalone.login.HttpServer.HttpServer._logStatus (Runtime class dictionary)
- standalone.login.HttpServer.HttpServer — DECLARES_METHOD → standalone.login.HttpServer.HttpServer.start_listening (Runtime class dictionary)
- standalone.login.HttpServer.HttpServer — DECLARES_METHOD → standalone.login.HttpServer.HttpServer.stop_listening (Runtime class dictionary)
- standalone.login.HttpServer.HttpServer — DECLARES_PROPERTY → standalone.login.HttpServer.HttpServer.name (Runtime property descriptor)
- standalone.login.HttpServer.HttpServer — INHERITS → BaseHTTPServer.HTTPServer (Runtime class __bases__)
- standalone.login.HttpServer.SocketError — INHERITS → exceptions.IOError (Runtime class __bases__)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread._Thread__bootstrap (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread._Thread__bootstrap_inner (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread._Thread__delete (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread._Thread__exc_clear (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread._Thread__exc_info (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread._Thread__stop (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread._reset_internal_locks (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread._set_daemon (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread._set_ident (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread.getName (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread.isAlive (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread.isDaemon (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread.is_alive (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread.join (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread.run (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread.setDaemon (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread.setName (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_METHOD → standalone.login.HttpServer.Thread.start (Runtime class dictionary)
- standalone.login.HttpServer.Thread — DECLARES_PROPERTY → standalone.login.HttpServer.Thread._block (Runtime property descriptor)
- standalone.login.HttpServer.Thread — DECLARES_PROPERTY → standalone.login.HttpServer.Thread.daemon (Runtime property descriptor)
- standalone.login.HttpServer.Thread — DECLARES_PROPERTY → standalone.login.HttpServer.Thread.ident (Runtime property descriptor)
- standalone.login.HttpServer.Thread — DECLARES_PROPERTY → standalone.login.HttpServer.Thread.name (Runtime property descriptor)
- standalone.login.HttpServer.Thread — INHERITS → threading._Verbose (Runtime class __bases__)
- standalone.login.HttpServer — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:50Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 33 relationships.
