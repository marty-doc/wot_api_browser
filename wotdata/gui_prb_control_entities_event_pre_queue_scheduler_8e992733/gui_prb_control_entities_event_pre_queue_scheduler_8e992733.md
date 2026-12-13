# gui.prb_control.entities.event.pre_queue.scheduler runtime API

- Module: gui.prb_control.entities.event.pre_queue.scheduler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:52Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.event.pre_queue.scheduler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseScheduler", 
    "EventScheduler", 
    "IEventBattlesController", 
    "PrimeTimeStatus", 
    "dependency", 
    "g_eventDispatcher"
  ]
}

### gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler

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

### gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler"
}

### gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler"
}

### gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventScheduler__eventBattlesCtrl", 
    "_EventScheduler__show", 
    "_EventScheduler__update", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler._EventScheduler__show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler"
}

### gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler._EventScheduler__update

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler"
}

### gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler"
}

### gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler"
}

### gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getConfig", 
    "isAvailable", 
    "isEnabled", 
    "isFrozen", 
    "onPrimeTimeStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController"
}

### gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController"
}

### gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController"
}

### gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController"
}

### gui.prb_control.entities.event.pre_queue.scheduler.PrimeTimeStatus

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

### gui.prb_control.entities.event.pre_queue.scheduler.g_eventDispatcher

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

- gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler — DECLARES_METHOD → gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler — DECLARES_METHOD → gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler — DECLARES_METHOD → gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler._EventScheduler__show (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler — DECLARES_METHOD → gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler._EventScheduler__update (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler — DECLARES_METHOD → gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler — DECLARES_METHOD → gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController — DECLARES_METHOD → gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController.getConfig (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController — DECLARES_METHOD → gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController.isAvailable (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController — DECLARES_METHOD → gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController — DECLARES_METHOD → gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController.isFrozen (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.event.pre_queue.scheduler.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prb_control.entities.event.pre_queue.scheduler — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.event.pre_queue.scheduler — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:52Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 17 relationships.
