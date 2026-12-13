# comp7_light.gui.prb_control.entities.pre_queue.ctx runtime API

- Module: comp7_light.gui.prb_control.entities.pre_queue.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:48Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### comp7_light.gui.prb_control.entities.pre_queue.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Comp7LightQueueCtx", 
    "QueueCtx", 
    "ReprInjector", 
    "absolute_import"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.ctx.Comp7LightQueueCtx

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

### comp7_light.gui.prb_control.entities.pre_queue.ctx.Comp7LightQueueCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.ctx.Comp7LightQueueCtx"
}

### comp7_light.gui.prb_control.entities.pre_queue.ctx.QueueCtx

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

### comp7_light.gui.prb_control.entities.pre_queue.ctx.QueueCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.ctx.QueueCtx"
}

### comp7_light.gui.prb_control.entities.pre_queue.ctx.ReprInjector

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

### comp7_light.gui.prb_control.entities.pre_queue.ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.ctx.ReprInjector"
}

### comp7_light.gui.prb_control.entities.pre_queue.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.ctx.ReprInjector"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.prb_control.entities.pre_queue.ctx.Comp7LightQueueCtx — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.ctx.Comp7LightQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.ctx.Comp7LightQueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.ctx.QueueCtx — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.ctx.QueueCtx.getRequestType (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.ctx.QueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.ctx.ReprInjector — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.ctx.ReprInjector.simple (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.ctx.ReprInjector — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.ctx.ReprInjector.withParent (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:48Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
