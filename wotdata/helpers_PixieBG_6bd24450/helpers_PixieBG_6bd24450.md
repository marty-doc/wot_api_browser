# helpers.PixieBG runtime API

- Module: helpers.PixieBG
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:45Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### helpers.PixieBG

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "Pixie", 
    "PixieBG", 
    "absolute_import", 
    "functools", 
    "weakref", 
    "xrange"
  ]
}

### helpers.PixieBG.LOG_CURRENT_EXCEPTION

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

### helpers.PixieBG.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.PixieBG.PixieBG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PixieBG__callback", 
    "_PixieBG__data", 
    "_PixieBG__loader", 
    "clear", 
    "destroy", 
    "enablePixie", 
    "force", 
    "name", 
    "onLoad", 
    "onPixieLoaded", 
    "pixie", 
    "scale", 
    "stopEmission", 
    "stopLoading"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.PixieBG.PixieBG.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieBG.PixieBG", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieBG.PixieBG.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieBG.PixieBG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceKill"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieBG.PixieBG.enablePixie

- Kind: method
- Signature: (pixie, turnOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieBG.PixieBG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "pixie", 
      "turnOn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieBG.PixieBG.force

- Kind: method
- Signature: (self, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieBG.PixieBG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieBG.PixieBG.onLoad

- Kind: method
- Signature: (pixieBGRef, newPixie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieBG.PixieBG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "pixieBGRef", 
      "newPixie"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieBG.PixieBG.onPixieLoaded

- Kind: method
- Signature: (self, newPixie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieBG.PixieBG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newPixie"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieBG.PixieBG.scale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieBG.PixieBG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieBG.PixieBG.stopEmission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieBG.PixieBG", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieBG.PixieBG.stopLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieBG.PixieBG", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieBG.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.PixieBG.PixieBG — DECLARES_METHOD → helpers.PixieBG.PixieBG.clear (Runtime class dictionary)
- helpers.PixieBG.PixieBG — DECLARES_METHOD → helpers.PixieBG.PixieBG.destroy (Runtime class dictionary)
- helpers.PixieBG.PixieBG — DECLARES_METHOD → helpers.PixieBG.PixieBG.enablePixie (Runtime class dictionary)
- helpers.PixieBG.PixieBG — DECLARES_METHOD → helpers.PixieBG.PixieBG.force (Runtime class dictionary)
- helpers.PixieBG.PixieBG — DECLARES_METHOD → helpers.PixieBG.PixieBG.onLoad (Runtime class dictionary)
- helpers.PixieBG.PixieBG — DECLARES_METHOD → helpers.PixieBG.PixieBG.onPixieLoaded (Runtime class dictionary)
- helpers.PixieBG.PixieBG — DECLARES_METHOD → helpers.PixieBG.PixieBG.scale (Runtime class dictionary)
- helpers.PixieBG.PixieBG — DECLARES_METHOD → helpers.PixieBG.PixieBG.stopEmission (Runtime class dictionary)
- helpers.PixieBG.PixieBG — DECLARES_METHOD → helpers.PixieBG.PixieBG.stopLoading (Runtime class dictionary)
- helpers.PixieBG.PixieBG — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.PixieBG.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.PixieBG — IMPORTS → Pixie (Runtime module namespace reference)
- helpers.PixieBG — IMPORTS → functools (Runtime module namespace reference)
- helpers.PixieBG — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:45Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 14 relationships.
