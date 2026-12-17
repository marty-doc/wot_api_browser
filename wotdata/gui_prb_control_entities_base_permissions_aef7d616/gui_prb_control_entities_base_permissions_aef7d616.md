# gui.prb_control.entities.base.permissions runtime API

- Module: gui.prb_control.entities.base.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:52Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "IPrbPermissions"
  ]
}

### gui.prb_control.entities.base.permissions.IPrbPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad", 
    "canExitFromQueue", 
    "canSendInvite", 
    "hasSquadArrow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.permissions.IPrbPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.permissions.IPrbPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/permissions.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.permissions.IPrbPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.permissions.IPrbPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/permissions.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.permissions.IPrbPermissions.canExitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.permissions.IPrbPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/permissions.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.permissions.IPrbPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.permissions.IPrbPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/permissions.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.permissions.IPrbPermissions.hasSquadArrow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.permissions.IPrbPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/permissions.py", 
    "first_line": 33, 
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

- gui.prb_control.entities.base.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.permissions.IPrbPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.permissions.IPrbPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.permissions.IPrbPermissions.canExitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.permissions.IPrbPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.permissions.IPrbPermissions.hasSquadArrow (Runtime class dictionary)
- gui.prb_control.entities.base.permissions.IPrbPermissions — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:52Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
