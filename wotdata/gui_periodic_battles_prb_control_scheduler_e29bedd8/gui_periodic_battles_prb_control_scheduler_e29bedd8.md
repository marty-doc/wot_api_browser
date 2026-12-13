# gui.periodic_battles.prb_control.scheduler runtime API

- Module: gui.periodic_battles.prb_control.scheduler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:33Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.periodic_battles.prb_control.scheduler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseScheduler", 
    "BigWorld", 
    "LeavePreQueueCtx", 
    "PeriodicScheduler", 
    "PrimeTimeStatus", 
    "SystemMessages", 
    "backport", 
    "first", 
    "g_eventDispatcher"
  ]
}

### gui.periodic_battles.prb_control.scheduler.BaseScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### gui.periodic_battles.prb_control.scheduler.BaseScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.BaseScheduler"
}

### gui.periodic_battles.prb_control.scheduler.BaseScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.BaseScheduler"
}

### gui.periodic_battles.prb_control.scheduler.LeavePreQueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

### gui.periodic_battles.prb_control.scheduler.LeavePreQueueCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.LeavePreQueueCtx"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_PeriodicScheduler__show", 
    "_checkControllerLeave", 
    "_checkEventEnding", 
    "_checkLeave", 
    "_doLeave", 
    "_getController", 
    "_getMessageParams", 
    "_getPrimeTimeStatus", 
    "_getResRoot", 
    "_hasConfiguredNotification", 
    "_initScheduler", 
    "_isEventEnded", 
    "_startListening", 
    "_stopListening", 
    "_updateScheduler", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._PeriodicScheduler__show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._checkControllerLeave

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._checkEventEnding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._checkLeave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._doLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getMessageParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getResRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._hasConfiguredNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._initScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._isEventEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._updateScheduler

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

### gui.periodic_battles.prb_control.scheduler.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.periodic_battles.prb_control.scheduler.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.periodic_battles.prb_control.scheduler.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.periodic_battles.prb_control.scheduler.BaseScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.BaseScheduler.fini (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.BaseScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.BaseScheduler.init (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.BaseScheduler — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.periodic_battles.prb_control.scheduler.LeavePreQueueCtx — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.LeavePreQueueCtx.getRequestType (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.LeavePreQueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._PeriodicScheduler__show (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._checkControllerLeave (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._checkEventEnding (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._checkLeave (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._doLeave (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getController (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getMessageParams (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getPrimeTimeStatus (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getResRoot (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._hasConfiguredNotification (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._initScheduler (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._isEventEnded (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._startListening (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._stopListening (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._updateScheduler (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler.fini (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler.init (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- gui.periodic_battles.prb_control.scheduler.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.periodic_battles.prb_control.scheduler — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.periodic_battles.prb_control.scheduler — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.periodic_battles.prb_control.scheduler — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.periodic_battles.prb_control.scheduler — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:33Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 28 relationships.
