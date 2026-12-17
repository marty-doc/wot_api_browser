# BWLogging runtime API

- Module: BWLogging
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:06Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### BWLogging

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BWLogRedirectionHandler", 
    "BWLogger", 
    "BigWorld", 
    "_bwRedirectionHandler", 
    "absolute_import", 
    "getBwHandler", 
    "init", 
    "json", 
    "logLevelToBigWorldFunction", 
    "logging", 
    "sys"
  ]
}

### BWLogging.BWLogRedirectionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "emit"
  ], 
  "bases": [
    "logging.Handler"
  ]
}

### BWLogging.BWLogRedirectionHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWLogging.BWLogRedirectionHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWLogging.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWLogging.BWLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HACK", 
    "NOTICE", 
    "TRACE", 
    "hack", 
    "notice", 
    "trace"
  ], 
  "bases": [
    "logging.Logger"
  ]
}

### BWLogging.BWLogger.hack

- Kind: method
- Signature: (self, msg, *args, **kw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWLogging.BWLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/BWLogging.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### BWLogging.BWLogger.notice

- Kind: method
- Signature: (self, msg, *args, **kw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWLogging.BWLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/BWLogging.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### BWLogging.BWLogger.trace

- Kind: method
- Signature: (self, msg, *args, **kw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWLogging.BWLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/BWLogging.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### BWLogging._bwRedirectionHandler

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "lock", 
      "type": "threading._RLock"
    }, 
    {
      "name": "_name", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "formatter", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogRedirectionHandler"
}

### BWLogging.getBwHandler

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWLogging.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWLogging.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWLogging.py", 
    "first_line": 102, 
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

- BWLogging.BWLogRedirectionHandler — DECLARES_METHOD → BWLogging.BWLogRedirectionHandler.emit (Runtime class dictionary)
- BWLogging.BWLogRedirectionHandler — INHERITS → logging.Handler (Runtime class __bases__)
- BWLogging.BWLogger — DECLARES_METHOD → BWLogging.BWLogger.hack (Runtime class dictionary)
- BWLogging.BWLogger — DECLARES_METHOD → BWLogging.BWLogger.notice (Runtime class dictionary)
- BWLogging.BWLogger — DECLARES_METHOD → BWLogging.BWLogger.trace (Runtime class dictionary)
- BWLogging.BWLogger — INHERITS → logging.Logger (Runtime class __bases__)
- BWLogging — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogRedirectionHandler (Instance found in module global namespace)
- BWLogging — IMPORTS → BigWorld (Runtime module namespace reference)
- BWLogging — IMPORTS → json (Runtime module namespace reference)
- BWLogging — IMPORTS → logging (Runtime module namespace reference)
- BWLogging — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:06Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 11 relationships.
