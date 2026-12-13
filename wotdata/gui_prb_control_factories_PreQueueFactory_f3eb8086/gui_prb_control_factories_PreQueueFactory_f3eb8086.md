# gui.prb_control.factories.PreQueueFactory runtime API

- Module: gui.prb_control.factories.PreQueueFactory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:02Z
- Symbols: 157
- Resources: 0

## Runtime symbols

### gui.prb_control.factories.PreQueueFactory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "CTRL_ENTITY_TYPE", 
    "ControlFactory", 
    "EventBattleEntity", 
    "EventBattleEntryPoint", 
    "FunctionalState", 
    "LOG_ERROR", 
    "LeavePreQueueCtx", 
    "MapboxEntity", 
    "MapboxEntryPoint", 
    "MapsTrainingEntity", 
    "MapsTrainingEntryPoint", 
    "PREBATTLE_ACTION_NAME", 
    "PreQueueEntity", 
    "PreQueueFactory", 
    "QUEUE_TYPE", 
    "RECENT_PRB_STORAGE", 
    "RandomEntity", 
    "RandomEntryPoint", 
    "RankedEntity", 
    "RankedEntryPoint", 
    "WinbackEntity", 
    "WinbackEntryPoint", 
    "_FLAG", 
    "collectEntryPoint", 
    "collectQueueEntity", 
    "prb_getters", 
    "prequeue_storage_getter", 
    "registerEntryPoint", 
    "registerQueueEntity", 
    "storage_getter"
  ]
}

### gui.prb_control.factories.PreQueueFactory.CTRL_ENTITY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.factories.PreQueueFactory.ControlFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_createEntityByType", 
    "_createEntryByAction", 
    "_createEntryByType", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createPlayerInfo", 
    "createStateEntity"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.factories.PreQueueFactory.ControlFactory._createEntityByType

- Kind: method
- Signature: (cls, entityType, available, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

### gui.prb_control.factories.PreQueueFactory.ControlFactory._createEntryByAction

- Kind: method
- Signature: (cls, action, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

### gui.prb_control.factories.PreQueueFactory.ControlFactory._createEntryByType

- Kind: method
- Signature: (cls, entryType, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

### gui.prb_control.factories.PreQueueFactory.ControlFactory.createEntity

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

### gui.prb_control.factories.PreQueueFactory.ControlFactory.createEntry

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

### gui.prb_control.factories.PreQueueFactory.ControlFactory.createEntryByAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

### gui.prb_control.factories.PreQueueFactory.ControlFactory.createLeaveCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

### gui.prb_control.factories.PreQueueFactory.ControlFactory.createPlayerInfo

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

### gui.prb_control.factories.PreQueueFactory.ControlFactory.createStateEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_EventBattleEntity__eventBattlesCtrl", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "init", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

### gui.prb_control.factories.PreQueueFactory.EventBattleEntryPoint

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

### gui.prb_control.factories.PreQueueFactory.FunctionalState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_FunctionalState__getQueueTypeByPrbType", 
    "ctrlTypeID", 
    "doLeaveToAcceptInvite", 
    "entityTypeID", 
    "funcFlags", 
    "funcState", 
    "hasLockedState", 
    "hasModalEntity", 
    "isInLegacy", 
    "isInPreQueue", 
    "isInSpecialPrebattle", 
    "isInUnit", 
    "isIntroMode", 
    "isNavigationDisabled", 
    "isQueueSelected", 
    "isReadyActionSupported", 
    "rosterType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.factories.PreQueueFactory.FunctionalState._FunctionalState__getQueueTypeByPrbType

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

### gui.prb_control.factories.PreQueueFactory.FunctionalState.doLeaveToAcceptInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

### gui.prb_control.factories.PreQueueFactory.FunctionalState.isInLegacy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

### gui.prb_control.factories.PreQueueFactory.FunctionalState.isInPreQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

### gui.prb_control.factories.PreQueueFactory.FunctionalState.isInSpecialPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

### gui.prb_control.factories.PreQueueFactory.FunctionalState.isInUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

### gui.prb_control.factories.PreQueueFactory.FunctionalState.isNavigationDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

### gui.prb_control.factories.PreQueueFactory.FunctionalState.isQueueSelected

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

### gui.prb_control.factories.PreQueueFactory.FunctionalState.isReadyActionSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

### gui.prb_control.factories.PreQueueFactory.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.factories.PreQueueFactory.LeavePreQueueCtx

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

### gui.prb_control.factories.PreQueueFactory.LeavePreQueueCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.LeavePreQueueCtx"
}

### gui.prb_control.factories.PreQueueFactory.MapboxEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "init", 
    "queue"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### gui.prb_control.factories.PreQueueFactory.MapboxEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapboxEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapboxEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapboxEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapboxEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapboxEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapboxEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapboxEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapboxEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapboxEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapboxEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapboxEntity.queue

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_MapboxEntryPoint__mapboxController", 
    "_getFilterStates", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

### gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint._getFilterStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint"
}

### gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint"
}

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "getPermissions", 
    "init", 
    "leave", 
    "mapsTrainingController"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._isNeedToShowSystemMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntryPoint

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

### gui.prb_control.factories.PreQueueFactory.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity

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

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity._isNeedToShowSystemMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity._validateParentControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.dequeue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getRequestCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onArenaJoinFailure

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onEnqueueError

- Kind: method
- Signature: (self, queueType, errorCode, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onKickedFromArena

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onKickedFromQueue

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.queue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_PreQueueFactory__createByQueueType", 
    "_PreQueueFactory__createDefaultEntity", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createStateEntity"
  ], 
  "bases": [
    "gui.prb_control.factories.ControlFactory.ControlFactory"
  ]
}

### gui.prb_control.factories.PreQueueFactory.PreQueueFactory._PreQueueFactory__createByQueueType

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueFactory"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueFactory._PreQueueFactory__createDefaultEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueFactory"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createEntity

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueFactory"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createEntry

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueFactory"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createEntryByAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueFactory"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createLeaveCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueFactory"
}

### gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createStateEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueFactory"
}

### gui.prb_control.factories.PreQueueFactory.QUEUE_TYPE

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

### gui.prb_control.factories.PreQueueFactory.RECENT_PRB_STORAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.factories.PreQueueFactory.RandomEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "init", 
    "queue"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### gui.prb_control.factories.PreQueueFactory.RandomEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

### gui.prb_control.factories.PreQueueFactory.RandomEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

### gui.prb_control.factories.PreQueueFactory.RandomEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

### gui.prb_control.factories.PreQueueFactory.RandomEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

### gui.prb_control.factories.PreQueueFactory.RandomEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

### gui.prb_control.factories.PreQueueFactory.RandomEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

### gui.prb_control.factories.PreQueueFactory.RandomEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

### gui.prb_control.factories.PreQueueFactory.RandomEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

### gui.prb_control.factories.PreQueueFactory.RandomEntity.queue

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

### gui.prb_control.factories.PreQueueFactory.RandomEntryPoint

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

### gui.prb_control.factories.PreQueueFactory.RankedEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_RankedEntity__processWelcome", 
    "_RankedEntity__rankedController", 
    "_RankedEntity__settingsCore", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "init", 
    "invalidate", 
    "leave", 
    "queue"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### gui.prb_control.factories.PreQueueFactory.RankedEntity._RankedEntity__processWelcome

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

### gui.prb_control.factories.PreQueueFactory.RankedEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

### gui.prb_control.factories.PreQueueFactory.RankedEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

### gui.prb_control.factories.PreQueueFactory.RankedEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

### gui.prb_control.factories.PreQueueFactory.RankedEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

### gui.prb_control.factories.PreQueueFactory.RankedEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

### gui.prb_control.factories.PreQueueFactory.RankedEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

### gui.prb_control.factories.PreQueueFactory.RankedEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

### gui.prb_control.factories.PreQueueFactory.RankedEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

### gui.prb_control.factories.PreQueueFactory.RankedEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

### gui.prb_control.factories.PreQueueFactory.RankedEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

### gui.prb_control.factories.PreQueueFactory.RankedEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

### gui.prb_control.factories.PreQueueFactory.RankedEntity.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

### gui.prb_control.factories.PreQueueFactory.RankedEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

### gui.prb_control.factories.PreQueueFactory.RankedEntity.queue

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

### gui.prb_control.factories.PreQueueFactory.RankedEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_RES_ROOT", 
    "_controller"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.entity.PeriodicEntryPoint"
  ]
}

### gui.prb_control.factories.PreQueueFactory.WinbackEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "forceRandomLeave", 
    "getPermissions", 
    "init", 
    "onEnqueued", 
    "queue"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### gui.prb_control.factories.PreQueueFactory.WinbackEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

### gui.prb_control.factories.PreQueueFactory.WinbackEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

### gui.prb_control.factories.PreQueueFactory.WinbackEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

### gui.prb_control.factories.PreQueueFactory.WinbackEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

### gui.prb_control.factories.PreQueueFactory.WinbackEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

### gui.prb_control.factories.PreQueueFactory.WinbackEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

### gui.prb_control.factories.PreQueueFactory.WinbackEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

### gui.prb_control.factories.PreQueueFactory.WinbackEntity.forceRandomLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

### gui.prb_control.factories.PreQueueFactory.WinbackEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

### gui.prb_control.factories.PreQueueFactory.WinbackEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

### gui.prb_control.factories.PreQueueFactory.WinbackEntity.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

### gui.prb_control.factories.PreQueueFactory.WinbackEntity.queue

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

### gui.prb_control.factories.PreQueueFactory.WinbackEntryPoint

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

### gui.prb_control.factories.PreQueueFactory._FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.prb_control.factories.PreQueueFactory.collectEntryPoint

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.factories.PreQueueFactory.collectQueueEntity

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.factories.PreQueueFactory.prequeue_storage_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

### gui.prb_control.factories.PreQueueFactory.registerEntryPoint

- Kind: function
- Signature: (actionName, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.factories.PreQueueFactory.registerQueueEntity

- Kind: function
- Signature: (queueType, queueCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.factories.PreQueueFactory.storage_getter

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

- gui.prb_control.factories.PreQueueFactory.CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.ControlFactory._createEntityByType (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.ControlFactory._createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.ControlFactory._createEntryByType (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.ControlFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.ControlFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.ControlFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.ControlFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.ControlFactory.createPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.ControlFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.EventBattleEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.EventBattleEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.EventBattleEntity._doQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.EventBattleEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.EventBattleEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.EventBattleEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.EventBattleEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.EventBattleEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.EventBattleEntity.init (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.EventBattleEntity.leave (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntryPoint — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.FunctionalState._FunctionalState__getQueueTypeByPrbType (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.FunctionalState.doLeaveToAcceptInvite (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.FunctionalState.isInLegacy (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.FunctionalState.isInPreQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.FunctionalState.isInSpecialPrebattle (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.FunctionalState.isInUnit (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.FunctionalState.isNavigationDisabled (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.FunctionalState.isQueueSelected (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.FunctionalState.isReadyActionSupported (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.LeavePreQueueCtx — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.LeavePreQueueCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.LeavePreQueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapboxEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapboxEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapboxEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapboxEntity._doQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapboxEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapboxEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapboxEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapboxEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapboxEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapboxEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapboxEntity.init (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapboxEntity.queue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint._getFilterStates (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint.select (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._doQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity.init (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity.leave (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntryPoint — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity._doQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity._validateParentControl (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.dequeue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.doAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.init (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.leave (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onDequeued (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onEnqueued (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.queue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.request (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueEntity.showGUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.PreQueueFactory — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueFactory._PreQueueFactory__createByQueueType (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueFactory — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueFactory._PreQueueFactory__createDefaultEntity (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueFactory — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueFactory — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueFactory — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueFactory — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueFactory — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueFactory — INHERITS → gui.prb_control.factories.ControlFactory.ControlFactory (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.RandomEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RandomEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RandomEntity._doQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RandomEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RandomEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RandomEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RandomEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RandomEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RandomEntity.init (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RandomEntity.queue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.RandomEntryPoint — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.RankedEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RankedEntity._RankedEntity__processWelcome (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RankedEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RankedEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RankedEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RankedEntity._doQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RankedEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RankedEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RankedEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RankedEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RankedEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RankedEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RankedEntity.init (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RankedEntity.invalidate (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RankedEntity.leave (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.RankedEntity.queue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.RankedEntryPoint — INHERITS → gui.periodic_battles.prb_control.entity.PeriodicEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.WinbackEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.WinbackEntity._doQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.WinbackEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.WinbackEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.WinbackEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.WinbackEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.WinbackEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.WinbackEntity.forceRandomLeave (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.WinbackEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.WinbackEntity.init (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.WinbackEntity.onEnqueued (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity — DECLARES_METHOD → gui.prb_control.factories.PreQueueFactory.WinbackEntity.queue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.WinbackEntryPoint — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory._FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.prequeue_storage_getter — INHERITS → gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.storage_getter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:02Z | runtime_introspection | Read-only REPL inventory: 157 symbols and 151 relationships.
