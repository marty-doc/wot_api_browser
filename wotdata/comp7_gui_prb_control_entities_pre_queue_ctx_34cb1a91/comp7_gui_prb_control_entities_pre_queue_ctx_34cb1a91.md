# comp7.gui.prb_control.entities.pre_queue.ctx runtime API

- Module: comp7.gui.prb_control.entities.pre_queue.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:56Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### comp7.gui.prb_control.entities.pre_queue.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Comp7QueueCtx", 
    "QueueCtx", 
    "ReprInjector", 
    "absolute_import"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.ctx.Comp7QueueCtx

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

### comp7.gui.prb_control.entities.pre_queue.ctx.Comp7QueueCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.ctx.Comp7QueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/pre_queue/ctx.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.ctx.QueueCtx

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

### comp7.gui.prb_control.entities.pre_queue.ctx.QueueCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.ctx.QueueCtx", 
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

### comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector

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

### comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector", 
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

### comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector", 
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

- comp7.gui.prb_control.entities.pre_queue.ctx.Comp7QueueCtx — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.ctx.Comp7QueueCtx.getVehicleInventoryID (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.ctx.Comp7QueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.ctx.QueueCtx — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.ctx.QueueCtx.getRequestType (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.ctx.QueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector.simple (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector.withParent (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:56Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
