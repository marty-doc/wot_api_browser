# grinch.gui.prb_control.entities.pre_queue.ctx runtime API

- Module: grinch.gui.prb_control.entities.pre_queue.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:31Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### grinch.gui.prb_control.entities.pre_queue.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GrinchQueueCtx", 
    "QUEUE_TYPE", 
    "QueueCtx", 
    "ReprInjector", 
    "absolute_import"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.ctx.GrinchQueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.ctx.GrinchQueueCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.ctx.GrinchQueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/prb_control/entities/pre_queue/ctx.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.pre_queue.ctx.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.ctx.QueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.ctx.QueueCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.ctx.QueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/ctx.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.pre_queue.ctx.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.ctx.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.pre_queue.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.ctx.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.prb_control.entities.pre_queue.ctx.GrinchQueueCtx — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.ctx.GrinchQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.ctx.GrinchQueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.ctx.QUEUE_TYPE — INHERITS → constants.QUEUE_TYPE (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.ctx.QUEUE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.ctx.QueueCtx — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.ctx.QueueCtx.getRequestType (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.ctx.QueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.ctx.ReprInjector — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.ctx.ReprInjector.simple (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.ctx.ReprInjector — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.ctx.ReprInjector.withParent (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:31Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 9 relationships.
