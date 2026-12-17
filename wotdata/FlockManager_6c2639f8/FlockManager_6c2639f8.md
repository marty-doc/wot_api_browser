# FlockManager runtime API

- Module: FlockManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:47Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### FlockManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BigWorld", 
    "FlockManager", 
    "Math", 
    "_FLOCK_ENABLED", 
    "absolute_import", 
    "g_FlockManager", 
    "getManager"
  ]
}

### FlockManager.FlockManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_FlockManager__onTrigger", 
    "_FlockManager__onVehicleEnter", 
    "_FlockManager__onVehicleLeave", 
    "addFlock", 
    "onProjectile", 
    "onSpaceLoaded", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### FlockManager.FlockManager._FlockManager__onTrigger

- Kind: method
- Signature: (self, flockId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockManager.FlockManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flockId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/FlockManager.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FlockManager.FlockManager._FlockManager__onVehicleEnter

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockManager.FlockManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/FlockManager.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FlockManager.FlockManager._FlockManager__onVehicleLeave

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockManager.FlockManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/FlockManager.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FlockManager.FlockManager.addFlock

- Kind: method
- Signature: (self, position, radius, explosionRadius, respawnTime, flock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockManager.FlockManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "position", 
      "radius", 
      "explosionRadius", 
      "respawnTime", 
      "flock"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/FlockManager.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FlockManager.FlockManager.onProjectile

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockManager.FlockManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/FlockManager.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FlockManager.FlockManager.onSpaceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockManager.FlockManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/FlockManager.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FlockManager.FlockManager.start

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockManager.FlockManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/FlockManager.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FlockManager.FlockManager.stop

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockManager.FlockManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/FlockManager.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FlockManager._FLOCK_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### FlockManager.g_FlockManager

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### FlockManager.getManager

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
    "filename": "scripts/client/FlockManager.py", 
    "first_line": 10, 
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

- FlockManager.FlockManager — DECLARES_METHOD → FlockManager.FlockManager._FlockManager__onTrigger (Runtime class dictionary)
- FlockManager.FlockManager — DECLARES_METHOD → FlockManager.FlockManager._FlockManager__onVehicleEnter (Runtime class dictionary)
- FlockManager.FlockManager — DECLARES_METHOD → FlockManager.FlockManager._FlockManager__onVehicleLeave (Runtime class dictionary)
- FlockManager.FlockManager — DECLARES_METHOD → FlockManager.FlockManager.addFlock (Runtime class dictionary)
- FlockManager.FlockManager — DECLARES_METHOD → FlockManager.FlockManager.onProjectile (Runtime class dictionary)
- FlockManager.FlockManager — DECLARES_METHOD → FlockManager.FlockManager.onSpaceLoaded (Runtime class dictionary)
- FlockManager.FlockManager — DECLARES_METHOD → FlockManager.FlockManager.start (Runtime class dictionary)
- FlockManager.FlockManager — DECLARES_METHOD → FlockManager.FlockManager.stop (Runtime class dictionary)
- FlockManager.FlockManager — INHERITS → __builtin__.object (Runtime class __bases__)
- FlockManager — IMPORTS → BigWorld (Runtime module namespace reference)
- FlockManager — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:47Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 11 relationships.
