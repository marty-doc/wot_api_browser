# helpers.EntityExtra runtime API

- Module: helpers.EntityExtra
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:24Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### helpers.EntityExtra

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "EntityExtra", 
    "LOG_CURRENT_EXCEPTION", 
    "SoftException", 
    "absolute_import"
  ]
}

### helpers.EntityExtra.EntityExtra

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_cleanup", 
    "_newData", 
    "_raiseWrongConfig", 
    "_readConfig", 
    "_start", 
    "_update", 
    "index", 
    "isRunningFor", 
    "name", 
    "prerequisites", 
    "startFor", 
    "stop", 
    "stopFor", 
    "updateFor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.EntityExtra.EntityExtra._cleanup

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EntityExtra.EntityExtra._newData

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EntityExtra.EntityExtra._raiseWrongConfig

- Kind: method
- Signature: (self, paramName, containerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "containerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EntityExtra.EntityExtra._readConfig

- Kind: method
- Signature: (self, dataSection, containerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataSection", 
      "containerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EntityExtra.EntityExtra._start

- Kind: method
- Signature: (self, data, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EntityExtra.EntityExtra._update

- Kind: method
- Signature: (self, data, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EntityExtra.EntityExtra.isRunningFor

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EntityExtra.EntityExtra.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EntityExtra.EntityExtra.startFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EntityExtra.EntityExtra.stop

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EntityExtra.EntityExtra.stopFor

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EntityExtra.EntityExtra.updateFor

- Kind: method
- Signature: (self, entity, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EntityExtra.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EntityExtra.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra._cleanup (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra._newData (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra._raiseWrongConfig (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra._readConfig (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra._start (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra._update (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra.isRunningFor (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra.prerequisites (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra.startFor (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra.stop (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra.stopFor (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra.updateFor (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EntityExtra.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:24Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 14 relationships.
