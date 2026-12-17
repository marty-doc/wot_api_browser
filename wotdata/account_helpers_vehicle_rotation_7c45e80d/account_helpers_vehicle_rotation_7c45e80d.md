# account_helpers.vehicle_rotation runtime API

- Module: account_helpers.vehicle_rotation
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:30Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### account_helpers.vehicle_rotation

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AccountCommands", 
    "VehicleRotation", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.vehicle_rotation.VehicleRotation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_VehicleRotation__onGetCacheResponse", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.vehicle_rotation.VehicleRotation._VehicleRotation__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.vehicle_rotation.VehicleRotation", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/vehicle_rotation.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.vehicle_rotation.VehicleRotation.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.vehicle_rotation.VehicleRotation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/vehicle_rotation.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.vehicle_rotation.VehicleRotation.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.vehicle_rotation.VehicleRotation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/vehicle_rotation.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.vehicle_rotation.VehicleRotation.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.vehicle_rotation.VehicleRotation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/vehicle_rotation.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.vehicle_rotation.VehicleRotation.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.vehicle_rotation.VehicleRotation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/vehicle_rotation.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.vehicle_rotation.VehicleRotation.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.vehicle_rotation.VehicleRotation", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/vehicle_rotation.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.vehicle_rotation.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.vehicle_rotation.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "diff", 
      "cache", 
      "parentKey", 
      "changeList", 
      "defaultCacheType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/diff_utils.py", 
    "first_line": 18, 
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

- account_helpers.vehicle_rotation.VehicleRotation — DECLARES_METHOD → account_helpers.vehicle_rotation.VehicleRotation._VehicleRotation__onGetCacheResponse (Runtime class dictionary)
- account_helpers.vehicle_rotation.VehicleRotation — DECLARES_METHOD → account_helpers.vehicle_rotation.VehicleRotation.getCache (Runtime class dictionary)
- account_helpers.vehicle_rotation.VehicleRotation — DECLARES_METHOD → account_helpers.vehicle_rotation.VehicleRotation.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.vehicle_rotation.VehicleRotation — DECLARES_METHOD → account_helpers.vehicle_rotation.VehicleRotation.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.vehicle_rotation.VehicleRotation — DECLARES_METHOD → account_helpers.vehicle_rotation.VehicleRotation.setAccount (Runtime class dictionary)
- account_helpers.vehicle_rotation.VehicleRotation — DECLARES_METHOD → account_helpers.vehicle_rotation.VehicleRotation.synchronize (Runtime class dictionary)
- account_helpers.vehicle_rotation.VehicleRotation — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.vehicle_rotation.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.vehicle_rotation — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:30Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
