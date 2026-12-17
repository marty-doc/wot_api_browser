# gui.periodic_battles.prb_control.entity runtime API

- Module: gui.periodic_battles.prb_control.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:07Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.periodic_battles.prb_control.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "PRE_QUEUE_JOIN_ERRORS", 
    "PeriodicEntryPoint", 
    "PreQueueEntryPoint", 
    "PrimeTimeStatus", 
    "SystemMessages", 
    "backport", 
    "g_prbCtrlEvents"
  ]
}

### gui.periodic_battles.prb_control.entity.PRE_QUEUE_JOIN_ERRORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DISABLED", 
    "NOT_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.periodic_battles.prb_control.entity.PeriodicEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_RES_ROOT", 
    "_controller", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

### gui.periodic_battles.prb_control.entity.PeriodicEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.entity.PeriodicEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/entity.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.entity.PreQueueEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_goToEntity", 
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

### gui.periodic_battles.prb_control.entity.PreQueueEntryPoint._goToEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.entity.PreQueueEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.entity.PreQueueEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.entity.PreQueueEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.entity.PreQueueEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.entity.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.periodic_battles.prb_control.entity.PRE_QUEUE_JOIN_ERRORS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.prb_control.entity.PeriodicEntryPoint — DECLARES_METHOD → gui.periodic_battles.prb_control.entity.PeriodicEntryPoint.select (Runtime class dictionary)
- gui.periodic_battles.prb_control.entity.PeriodicEntryPoint — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- gui.periodic_battles.prb_control.entity.PreQueueEntryPoint — DECLARES_METHOD → gui.periodic_battles.prb_control.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- gui.periodic_battles.prb_control.entity.PreQueueEntryPoint — DECLARES_METHOD → gui.periodic_battles.prb_control.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- gui.periodic_battles.prb_control.entity.PreQueueEntryPoint — DECLARES_METHOD → gui.periodic_battles.prb_control.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- gui.periodic_battles.prb_control.entity.PreQueueEntryPoint — DECLARES_METHOD → gui.periodic_battles.prb_control.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.periodic_battles.prb_control.entity.PreQueueEntryPoint — DECLARES_METHOD → gui.periodic_battles.prb_control.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- gui.periodic_battles.prb_control.entity.PreQueueEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.periodic_battles.prb_control.entity.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.periodic_battles.prb_control.entity — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.periodic_battles.prb_control.entity — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:07Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 12 relationships.
