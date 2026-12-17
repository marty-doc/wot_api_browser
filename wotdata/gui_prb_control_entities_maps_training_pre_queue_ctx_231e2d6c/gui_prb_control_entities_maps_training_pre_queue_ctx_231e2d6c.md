# gui.prb_control.entities.maps_training.pre_queue.ctx runtime API

- Module: gui.prb_control.entities.maps_training.pre_queue.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:30Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.maps_training.pre_queue.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "MapsTrainingQueueCtx", 
    "QUEUE_TYPE", 
    "QueueCtx", 
    "ReprInjector"
  ]
}

### gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

### gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx.getSelectedMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/ctx.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx.getSelectedTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/ctx.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/ctx.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.maps_training.pre_queue.ctx.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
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

### gui.prb_control.entities.maps_training.pre_queue.ctx.QueueCtx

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

### gui.prb_control.entities.maps_training.pre_queue.ctx.QueueCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.ctx.QueueCtx", 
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

### gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector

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

### gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector", 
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

### gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector", 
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

- gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx.getSelectedMap (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx.getSelectedTeam (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx.getSelectedVehicle (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.ctx.QueueCtx — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.ctx.QueueCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.ctx.QueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:30Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 9 relationships.
