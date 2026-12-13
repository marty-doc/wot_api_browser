# frontline.gui.prb_control.entities.epic.pre_queue.ctx runtime API

- Module: frontline.gui.prb_control.entities.epic.pre_queue.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:50Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### frontline.gui.prb_control.entities.epic.pre_queue.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "EpicQueueCtx", 
    "QUEUE_TYPE", 
    "QueueCtx", 
    "ReprInjector", 
    "absolute_import"
  ]
}

### frontline.gui.prb_control.entities.epic.pre_queue.ctx.EpicQueueCtx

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

### frontline.gui.prb_control.entities.epic.pre_queue.ctx.EpicQueueCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.ctx.EpicQueueCtx"
}

### frontline.gui.prb_control.entities.epic.pre_queue.ctx.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### frontline.gui.prb_control.entities.epic.pre_queue.ctx.QueueCtx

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

### frontline.gui.prb_control.entities.epic.pre_queue.ctx.QueueCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.ctx.QueueCtx"
}

### frontline.gui.prb_control.entities.epic.pre_queue.ctx.ReprInjector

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

### frontline.gui.prb_control.entities.epic.pre_queue.ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.ctx.ReprInjector"
}

### frontline.gui.prb_control.entities.epic.pre_queue.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.ctx.ReprInjector"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.prb_control.entities.epic.pre_queue.ctx.EpicQueueCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.ctx.EpicQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.ctx.EpicQueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.ctx.QueueCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.ctx.QueueCtx.getRequestType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.ctx.QueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.ctx.ReprInjector — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.ctx.ReprInjector.simple (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.ctx.ReprInjector — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.ctx.ReprInjector.withParent (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:50Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 7 relationships.
