# last_stand.gui.prb_control.entities.pre_queue.ctx runtime API

- Module: last_stand.gui.prb_control.entities.pre_queue.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:23Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### last_stand.gui.prb_control.entities.pre_queue.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "LastStandQueueCtx", 
    "QueueCtx", 
    "ReprInjector", 
    "absolute_import"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.ctx.LastStandQueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.ctx.LastStandQueueCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.ctx.LastStandQueueCtx"
}

### last_stand.gui.prb_control.entities.pre_queue.ctx.QueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.ctx.QueueCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.ctx.QueueCtx"
}

### last_stand.gui.prb_control.entities.pre_queue.ctx.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.ctx.ReprInjector"
}

### last_stand.gui.prb_control.entities.pre_queue.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.ctx.ReprInjector"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.prb_control.entities.pre_queue.ctx.LastStandQueueCtx — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.ctx.LastStandQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.ctx.LastStandQueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.ctx.QueueCtx — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.ctx.QueueCtx.getRequestType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.ctx.QueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.ctx.ReprInjector — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.ctx.ReprInjector.simple (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.ctx.ReprInjector — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.ctx.ReprInjector.withParent (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:23Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
