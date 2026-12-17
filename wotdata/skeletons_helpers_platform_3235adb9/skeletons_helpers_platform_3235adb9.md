# skeletons.helpers.platform runtime API

- Module: skeletons.helpers.platform
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:34Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### skeletons.helpers.platform

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IPublishPlatform", 
    "absolute_import", 
    "typing"
  ]
}

### skeletons.helpers.platform.IPublishPlatform

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "fini", 
    "init", 
    "isConnected", 
    "isInited", 
    "onOverlay", 
    "onPayment"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.helpers.platform.IPublishPlatform.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.helpers.platform.IPublishPlatform", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/platform.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.helpers.platform.IPublishPlatform.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.helpers.platform.IPublishPlatform", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/platform.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.helpers.platform.IPublishPlatform.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.helpers.platform.IPublishPlatform", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/platform.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.helpers.platform.IPublishPlatform.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.helpers.platform.IPublishPlatform", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/platform.py", 
    "first_line": 37, 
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

- skeletons.helpers.platform.IPublishPlatform — DECLARES_METHOD → skeletons.helpers.platform.IPublishPlatform.fini (Runtime class dictionary)
- skeletons.helpers.platform.IPublishPlatform — DECLARES_METHOD → skeletons.helpers.platform.IPublishPlatform.init (Runtime class dictionary)
- skeletons.helpers.platform.IPublishPlatform — DECLARES_METHOD → skeletons.helpers.platform.IPublishPlatform.isConnected (Runtime class dictionary)
- skeletons.helpers.platform.IPublishPlatform — DECLARES_METHOD → skeletons.helpers.platform.IPublishPlatform.isInited (Runtime class dictionary)
- skeletons.helpers.platform.IPublishPlatform — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.helpers.platform — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:34Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
