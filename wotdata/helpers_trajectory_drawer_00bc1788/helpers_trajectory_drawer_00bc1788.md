# helpers.trajectory_drawer runtime API

- Module: helpers.trajectory_drawer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:59Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### helpers.trajectory_drawer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "IS_DEVELOPMENT", 
    "LOG_CURRENT_EXCEPTION", 
    "TrajectoryDrawer", 
    "_TrajectoryDrawerImpl", 
    "absolute_import"
  ]
}

### helpers.trajectory_drawer.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.trajectory_drawer.LOG_CURRENT_EXCEPTION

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

### helpers.trajectory_drawer.TrajectoryDrawer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TrajectoryDrawer__impl", 
    "addProjectile", 
    "destroy", 
    "removeProjectile"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.trajectory_drawer.TrajectoryDrawer.addProjectile

- Kind: method
- Signature: (self, shotID, attackerID, startPoint, velocity, gravity, maxDistance, isOwnShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.trajectory_drawer.TrajectoryDrawer", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "shotID", 
      "attackerID", 
      "startPoint", 
      "velocity", 
      "gravity", 
      "maxDistance", 
      "isOwnShot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/trajectory_drawer.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.trajectory_drawer.TrajectoryDrawer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.trajectory_drawer.TrajectoryDrawer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/trajectory_drawer.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.trajectory_drawer.TrajectoryDrawer.removeProjectile

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.trajectory_drawer.TrajectoryDrawer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/trajectory_drawer.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.trajectory_drawer._TrajectoryDrawerImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_TrajectoryDrawerImpl__castBool", 
    "_TrajectoryDrawerImpl__drawer", 
    "_TrajectoryDrawerImpl__gameObject", 
    "_TrajectoryDrawerImpl__getEnabled", 
    "_TrajectoryDrawerImpl__isEnabled", 
    "_TrajectoryDrawerImpl__setEnabled", 
    "_TrajectoryDrawerImpl__spaceID", 
    "addProjectile", 
    "destroy", 
    "removeProjectile"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.trajectory_drawer._TrajectoryDrawerImpl._TrajectoryDrawerImpl__castBool

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.trajectory_drawer._TrajectoryDrawerImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/trajectory_drawer.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.trajectory_drawer._TrajectoryDrawerImpl._TrajectoryDrawerImpl__getEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.trajectory_drawer._TrajectoryDrawerImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/trajectory_drawer.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.trajectory_drawer._TrajectoryDrawerImpl._TrajectoryDrawerImpl__setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.trajectory_drawer._TrajectoryDrawerImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/trajectory_drawer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.trajectory_drawer._TrajectoryDrawerImpl.addProjectile

- Kind: method
- Signature: (self, shotID, attackerID, startPoint, velocity, gravity, maxDistance, isOwnShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.trajectory_drawer._TrajectoryDrawerImpl", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "shotID", 
      "attackerID", 
      "startPoint", 
      "velocity", 
      "gravity", 
      "maxDistance", 
      "isOwnShot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/trajectory_drawer.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.trajectory_drawer._TrajectoryDrawerImpl.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.trajectory_drawer._TrajectoryDrawerImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/trajectory_drawer.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.trajectory_drawer._TrajectoryDrawerImpl.removeProjectile

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.trajectory_drawer._TrajectoryDrawerImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/trajectory_drawer.py", 
    "first_line": 55, 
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

- helpers.trajectory_drawer.TrajectoryDrawer — DECLARES_METHOD → helpers.trajectory_drawer.TrajectoryDrawer.addProjectile (Runtime class dictionary)
- helpers.trajectory_drawer.TrajectoryDrawer — DECLARES_METHOD → helpers.trajectory_drawer.TrajectoryDrawer.destroy (Runtime class dictionary)
- helpers.trajectory_drawer.TrajectoryDrawer — DECLARES_METHOD → helpers.trajectory_drawer.TrajectoryDrawer.removeProjectile (Runtime class dictionary)
- helpers.trajectory_drawer.TrajectoryDrawer — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.trajectory_drawer._TrajectoryDrawerImpl — DECLARES_METHOD → helpers.trajectory_drawer._TrajectoryDrawerImpl._TrajectoryDrawerImpl__castBool (Runtime class dictionary)
- helpers.trajectory_drawer._TrajectoryDrawerImpl — DECLARES_METHOD → helpers.trajectory_drawer._TrajectoryDrawerImpl._TrajectoryDrawerImpl__getEnabled (Runtime class dictionary)
- helpers.trajectory_drawer._TrajectoryDrawerImpl — DECLARES_METHOD → helpers.trajectory_drawer._TrajectoryDrawerImpl._TrajectoryDrawerImpl__setEnabled (Runtime class dictionary)
- helpers.trajectory_drawer._TrajectoryDrawerImpl — DECLARES_METHOD → helpers.trajectory_drawer._TrajectoryDrawerImpl.addProjectile (Runtime class dictionary)
- helpers.trajectory_drawer._TrajectoryDrawerImpl — DECLARES_METHOD → helpers.trajectory_drawer._TrajectoryDrawerImpl.destroy (Runtime class dictionary)
- helpers.trajectory_drawer._TrajectoryDrawerImpl — DECLARES_METHOD → helpers.trajectory_drawer._TrajectoryDrawerImpl.removeProjectile (Runtime class dictionary)
- helpers.trajectory_drawer._TrajectoryDrawerImpl — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.trajectory_drawer — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.trajectory_drawer — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:59Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 13 relationships.
