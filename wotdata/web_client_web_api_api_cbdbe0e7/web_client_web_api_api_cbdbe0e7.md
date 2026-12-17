# web.client_web_api.api runtime API

- Module: web.client_web_api.api
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:23Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### web.client_web_api.api

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "C2WHandler", 
    "_DATA", 
    "_TIME", 
    "_TYPE", 
    "absolute_import", 
    "c2w", 
    "json", 
    "time", 
    "typing", 
    "weakref"
  ]
}

### web.client_web_api.api.C2WHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.client_web_api.api.C2WHandler._C2WHandler__cachePrevious

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.api.C2WHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eTime", 
      "eType", 
      "eData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.api.C2WHandler._C2WHandler__hashedEvent

- Kind: method
- Signature: (webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.api.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "webEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.api.C2WHandler._C2WHandler__isDuplicate

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.api.C2WHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eTime", 
      "eType", 
      "eData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.api.C2WHandler._sendWebEvent

- Kind: method
- Signature: (self, webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.api.C2WHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "webEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.api.C2WHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.api.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.api.C2WHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.api.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.api.C2WHandler.preventIdentical

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.api.C2WHandler"
}

### web.client_web_api.api._DATA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### web.client_web_api.api._TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### web.client_web_api.api._TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### web.client_web_api.api.c2w

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "preventIdentical"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/web/client_web_api/api.py", 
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

- web.client_web_api.api.C2WHandler — DECLARES_METHOD → web.client_web_api.api.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.api.C2WHandler — DECLARES_METHOD → web.client_web_api.api.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.api.C2WHandler — DECLARES_METHOD → web.client_web_api.api.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.api.C2WHandler — DECLARES_METHOD → web.client_web_api.api.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.api.C2WHandler — DECLARES_METHOD → web.client_web_api.api.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.api.C2WHandler — DECLARES_METHOD → web.client_web_api.api.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.api.C2WHandler — DECLARES_PROPERTY → web.client_web_api.api.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.api.C2WHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.api — IMPORTS → json (Runtime module namespace reference)
- web.client_web_api.api — IMPORTS → time (Runtime module namespace reference)
- web.client_web_api.api — IMPORTS → typing (Runtime module namespace reference)
- web.client_web_api.api — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:23Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
