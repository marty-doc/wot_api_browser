# gui.prb_control.entities.base.scheduler runtime API

- Module: gui.prb_control.entities.base.scheduler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:46Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.scheduler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseScheduler", 
    "Notifiable", 
    "weakref"
  ]
}

### gui.prb_control.entities.base.scheduler.BaseScheduler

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

### gui.prb_control.entities.base.scheduler.BaseScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.scheduler.BaseScheduler"
}

### gui.prb_control.entities.base.scheduler.BaseScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.scheduler.BaseScheduler"
}

### gui.prb_control.entities.base.scheduler.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.scheduler.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.scheduler.Notifiable"
}

### gui.prb_control.entities.base.scheduler.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.scheduler.Notifiable"
}

### gui.prb_control.entities.base.scheduler.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.scheduler.Notifiable"
}

### gui.prb_control.entities.base.scheduler.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.scheduler.Notifiable"
}

### gui.prb_control.entities.base.scheduler.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.scheduler.Notifiable"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.scheduler.BaseScheduler — DECLARES_METHOD → gui.prb_control.entities.base.scheduler.BaseScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.base.scheduler.BaseScheduler — DECLARES_METHOD → gui.prb_control.entities.base.scheduler.BaseScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.base.scheduler.BaseScheduler — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.prb_control.entities.base.scheduler.Notifiable — DECLARES_METHOD → gui.prb_control.entities.base.scheduler.Notifiable.addNotificator (Runtime class dictionary)
- gui.prb_control.entities.base.scheduler.Notifiable — DECLARES_METHOD → gui.prb_control.entities.base.scheduler.Notifiable.addNotificators (Runtime class dictionary)
- gui.prb_control.entities.base.scheduler.Notifiable — DECLARES_METHOD → gui.prb_control.entities.base.scheduler.Notifiable.clearNotification (Runtime class dictionary)
- gui.prb_control.entities.base.scheduler.Notifiable — DECLARES_METHOD → gui.prb_control.entities.base.scheduler.Notifiable.startNotification (Runtime class dictionary)
- gui.prb_control.entities.base.scheduler.Notifiable — DECLARES_METHOD → gui.prb_control.entities.base.scheduler.Notifiable.stopNotification (Runtime class dictionary)
- gui.prb_control.entities.base.scheduler.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.scheduler — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:46Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 10 relationships.
