# gui.periodic_battles.prb_control.scheduler runtime API

- Module: gui.periodic_battles.prb_control.scheduler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:07Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.periodic_battles.prb_control.scheduler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 2, 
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
  "owner_class": "gui.periodic_battles.prb_control.scheduler.BaseScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/scheduler.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.BaseScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.BaseScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/scheduler.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.LeavePreQueueCtx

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

### gui.periodic_battles.prb_control.scheduler.LeavePreQueueCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.LeavePreQueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/ctx.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._checkControllerLeave

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._checkEventEnding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._checkLeave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "controller", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._doLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getMessageParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getResRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._hasConfiguredNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._initScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._isEventEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._updateScheduler

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.scheduler.PrimeTimeStatus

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

### gui.periodic_battles.prb_control.scheduler.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
      "type": "__builtin__.weakproxy"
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

- 2026-12-17T12:26:07Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 28 relationships.
