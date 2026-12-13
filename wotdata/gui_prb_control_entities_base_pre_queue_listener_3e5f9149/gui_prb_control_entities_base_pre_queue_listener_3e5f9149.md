# gui.prb_control.entities.base.pre_queue.listener runtime API

- Module: gui.prb_control.entities.base.pre_queue.listener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:46Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.pre_queue.listener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IPrbListener", 
    "IPreQueueListener"
  ]
}

### gui.prb_control.entities.base.pre_queue.listener.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.pre_queue.listener.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPrbListener"
}

### gui.prb_control.entities.base.pre_queue.listener.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPrbListener"
}

### gui.prb_control.entities.base.pre_queue.listener.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPrbListener"
}

### gui.prb_control.entities.base.pre_queue.listener.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPrbListener"
}

### gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPreQueueSettingsChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onArenaJoinFailure

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
}

### gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
}

### gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onEnqueueError

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
}

### gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
}

### gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onKickedFromArena

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
}

### gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onKickedFromQueue

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
}

### gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onPreQueueSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.pre_queue.listener.IPrbListener — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.listener.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPrbListener — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.listener.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPrbListener — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.listener.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.listener.IPrbListener — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.listener.IPrbListener.prbEntity (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.listener.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onArenaJoinFailure (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onDequeued (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onEnqueueError (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onEnqueued (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onKickedFromArena (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onPreQueueSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:46Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 13 relationships.
