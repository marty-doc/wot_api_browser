# grinch.gui.prb_control.entities.pre_queue.entity runtime API

- Module: grinch.gui.prb_control.entities.pre_queue.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:40Z
- Symbols: 97
- Resources: 0

## Runtime symbols

### grinch.gui.prb_control.entities.pre_queue.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BigWorld", 
    "FUNCTIONAL_FLAG", 
    "GrinchActionsValidator", 
    "GrinchEntity", 
    "GrinchEntryPoint", 
    "GrinchPermissions", 
    "GrinchQueueCtx", 
    "GrinchScheduler", 
    "IGrinchController", 
    "PREBATTLE_ACTION_NAME", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "QUEUE_TYPE", 
    "RECENT_PRB_STORAGE", 
    "SELECTOR_BATTLE_TYPES", 
    "SelectResult", 
    "absolute_import", 
    "canSelectPrbEntity", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "selectorUtils", 
    "showHangar", 
    "storage_getter"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_GrinchEntity__grinchCtrl", 
    "_accountComponent", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToHangar", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "canInvite", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "init", 
    "storage"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._accountComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.canInvite

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "canCreateSquad", 
    "grinchCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchPermissions"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchQueueCtx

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

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchQueueCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchQueueCtx"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_GrinchScheduler__grinchCtrl", 
    "_GrinchScheduler__update", 
    "_doLeave", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler._GrinchScheduler__update

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler._doLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler"
}

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler"
}

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "GRINCH", 
    "GRINCH_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "_validateParentControl", 
    "dequeue", 
    "doAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "isInQueue", 
    "leave", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "queue", 
    "request", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError

- Kind: method
- Signature: (self, queueType, errorCode, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_goToEntity", 
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

### grinch.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.entity.RECENT_PRB_STORAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.prb_control.entities.pre_queue.entity.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.entity.SelectResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SelectResult(isProcessed, newEntry)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### grinch.gui.prb_control.entities.pre_queue.entity.SelectResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### grinch.gui.prb_control.entities.pre_queue.entity.SelectResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### grinch.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### grinch.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### grinch.gui.prb_control.entities.pre_queue.entity.canSelectPrbEntity

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.prb_control.entities.pre_queue.entity.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### grinch.gui.prb_control.entities.pre_queue.entity.g_eventDispatcher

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

### grinch.gui.prb_control.entities.pre_queue.entity.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.prb_control.entities.pre_queue.entity.storage_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator._createStateValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator._createVehiclesValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._createActionsValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._createScheduler (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._doDequeue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._doQueue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._exitFromQueueUI (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._goToHangar (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._goToQueueUI (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._makeQueueCtxByAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.canInvite (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.doSelectAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.getPermissions (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.init (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity — DECLARES_PROPERTY → grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._accountComponent (Runtime property descriptor)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntryPoint — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchPermissions — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchPermissions.canCreateSquad (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchPermissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchQueueCtx — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchQueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler._GrinchScheduler__update (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler._doLeave (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler.init (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController — DECLARES_PROPERTY → grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE — INHERITS → constants.QUEUE_TYPE (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_PROPERTY → grinch.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- grinch.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_PROPERTY → grinch.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- grinch.gui.prb_control.entities.pre_queue.entity.SelectResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.storage_getter — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- grinch.gui.prb_control.entities.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- grinch.gui.prb_control.entities.pre_queue.entity — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.gui.prb_control.entities.pre_queue.entity — IMPORTS → gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- grinch.gui.prb_control.entities.pre_queue.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:08Z | runtime_introspection | Read-only REPL inventory: 97 symbols and 101 relationships.
- 2026-12-13T12:18:40Z | runtime_introspection | Read-only REPL inventory: 97 symbols and 101 relationships.
