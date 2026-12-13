# gui.prb_control.entities.base.pre_queue.entity runtime API

- Module: gui.prb_control.entities.base.pre_queue.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:46Z
- Symbols: 149
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.pre_queue.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BasePrbEntity", 
    "BasePrbEntryPoint", 
    "BasePreQueueEntity", 
    "CTRL_ENTITY_TYPE", 
    "DequeueCtx", 
    "FUNCTIONAL_FLAG", 
    "IPreQueueListener", 
    "JoinPreQueueModeCtx", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "ListenersCollection", 
    "PrbCtrlRequestCtx", 
    "PreQueueActionsValidator", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueuePermissions", 
    "PreQueueSubscriber", 
    "QUEUE_TYPE", 
    "REQUEST_TYPE", 
    "SoftException", 
    "SystemMessages", 
    "g_eventDispatcher", 
    "g_playerEvents", 
    "g_prbCtrlEvents", 
    "messages", 
    "prb_getters", 
    "rally_dialog_meta"
  ]
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_BasePrbEntity__showDefaultDialog", 
    "_createActionsValidator", 
    "_createCooldownManager", 
    "_createScheduler", 
    "_goToHangar", 
    "canDoActionWithoutVehicle", 
    "canInvite", 
    "canKeepMode", 
    "canPlayerDoAction", 
    "canSwitch", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getConfirmDialogMeta", 
    "getCtrlType", 
    "getEntityType", 
    "getID", 
    "getIntroType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "invalidate", 
    "isActive", 
    "isCommander", 
    "isInCoolDown", 
    "isInQueue", 
    "isPlayerJoined", 
    "leave", 
    "rejoin", 
    "request", 
    "resetCoolDown", 
    "resetPlayerState", 
    "restore", 
    "setCoolDown", 
    "showDialog", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator", 
    "gui.prb_control.entities.base.entity.PrbFunctionalFlags"
  ]
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity._BasePrbEntity__showDefaultDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity._createCooldownManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.canDoActionWithoutVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.canInvite

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.canPlayerDoAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.canSwitch

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.fini

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.getCtrlType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.getIntroType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.getRequestCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.init

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.isCommander

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.isPlayerJoined

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.resetCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.restore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.setCoolDown

- Kind: method
- Signature: (self, requestType, coolDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.showDialog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "canCreate", 
    "canJoin", 
    "configure", 
    "create", 
    "isVisualOnly", 
    "join", 
    "makeDefCtx", 
    "select", 
    "setAccountsToInvite", 
    "setExtData", 
    "setKeepCurrentView"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.PrbFunctionalFlags"
  ]
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.canCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.canJoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.configure

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.isVisualOnly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.setAccountsToInvite

- Kind: method
- Signature: (self, accountsToInvite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.setExtData

- Kind: method
- Signature: (self, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.setKeepCurrentView

- Kind: method
- Signature: (self, keepCurrentView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "exitFromQueue", 
    "getCtrlType", 
    "hasGUIPage"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntity"
  ]
}

### gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity.getCtrlType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity.hasGUIPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.CTRL_ENTITY_TYPE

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

### gui.prb_control.entities.base.pre_queue.entity.DequeueCtx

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

### gui.prb_control.entities.base.pre_queue.entity.DequeueCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.DequeueCtx"
}

### gui.prb_control.entities.base.pre_queue.entity.FUNCTIONAL_FLAG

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

### gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener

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

### gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener.onArenaJoinFailure

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener"
}

### gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener"
}

### gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener.onEnqueueError

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener"
}

### gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener"
}

### gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener.onKickedFromArena

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener"
}

### gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener.onKickedFromQueue

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener"
}

### gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener.onPreQueueSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener"
}

### gui.prb_control.entities.base.pre_queue.entity.JoinPreQueueModeCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

### gui.prb_control.entities.base.pre_queue.entity.JoinPreQueueModeCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.JoinPreQueueModeCtx"
}

### gui.prb_control.entities.base.pre_queue.entity.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.pre_queue.entity.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.pre_queue.entity.ListenersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_invokeListeners", 
    "_setListenerClass", 
    "addListener", 
    "addMutualListeners", 
    "clear", 
    "getListenersIterator", 
    "hasListener", 
    "removeListener", 
    "resume", 
    "suspend"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.IListenersCollection"
  ]
}

### gui.prb_control.entities.base.pre_queue.entity.ListenersCollection._invokeListeners

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.ListenersCollection"
}

### gui.prb_control.entities.base.pre_queue.entity.ListenersCollection._setListenerClass

- Kind: method
- Signature: (self, listenerClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.ListenersCollection"
}

### gui.prb_control.entities.base.pre_queue.entity.ListenersCollection.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.ListenersCollection"
}

### gui.prb_control.entities.base.pre_queue.entity.ListenersCollection.addMutualListeners

- Kind: method
- Signature: (self, mutualListeners)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.ListenersCollection"
}

### gui.prb_control.entities.base.pre_queue.entity.ListenersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.ListenersCollection"
}

### gui.prb_control.entities.base.pre_queue.entity.ListenersCollection.getListenersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.ListenersCollection"
}

### gui.prb_control.entities.base.pre_queue.entity.ListenersCollection.hasListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.ListenersCollection"
}

### gui.prb_control.entities.base.pre_queue.entity.ListenersCollection.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.ListenersCollection"
}

### gui.prb_control.entities.base.pre_queue.entity.ListenersCollection.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.ListenersCollection"
}

### gui.prb_control.entities.base.pre_queue.entity.ListenersCollection.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.ListenersCollection"
}

### gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_PrbCtrlRequestCtx__ctrlType", 
    "_PrbCtrlRequestCtx__entityID", 
    "_PrbCtrlRequestCtx__entityType", 
    "_PrbCtrlRequestCtx__flags", 
    "_PrbCtrlRequestCtx__isForced", 
    "addFlags", 
    "clearFlags", 
    "getCtrlType", 
    "getCtrlTypeName", 
    "getEnityID", 
    "getEntityType", 
    "getFlags", 
    "getFlagsToStrings", 
    "hasFlags", 
    "isForced", 
    "removeFlags", 
    "setForced"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

### gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.addFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.clearFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.getCtrlType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.getCtrlTypeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.getEnityID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.getFlagsToStrings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.hasFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.isForced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.removeFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.setForced

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createPreviewVehiclesValidator", 
    "_createStateValidator", 
    "_createTutorialValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator._createPreviewVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator._createTutorialValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity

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

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity._validateParentControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.dequeue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.getRequestCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.onEnqueueError

- Kind: method
- Signature: (self, queueType, errorCode, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.queue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint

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

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueuePermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueuePermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueuePermissions"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueuePermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueuePermissions"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueSubscriber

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

### gui.prb_control.entities.base.pre_queue.entity.PreQueueSubscriber.subscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueSubscriber"
}

### gui.prb_control.entities.base.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.entity.PreQueueSubscriber"
}

### gui.prb_control.entities.base.pre_queue.entity.QUEUE_TYPE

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

### gui.prb_control.entities.base.pre_queue.entity.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.pre_queue.entity.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.prb_control.entities.base.pre_queue.entity.g_eventDispatcher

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

### gui.prb_control.entities.base.pre_queue.entity.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity._BasePrbEntity__showDefaultDialog (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity._createCooldownManager (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.canDoActionWithoutVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.canInvite (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.canSwitch (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.getIntroType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.getRequestCtx (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.invalidate (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.isActive (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.isInCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.request (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.resetCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.restore (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.setCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.showDialog (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntity — INHERITS → gui.prb_control.entities.base.entity.PrbFunctionalFlags (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.canCreate (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.canJoin (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.configure (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.isVisualOnly (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.setAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.setExtData (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint.setKeepCurrentView (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePrbEntryPoint — INHERITS → gui.prb_control.entities.base.entity.PrbFunctionalFlags (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity.hasGUIPage (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntity (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.DequeueCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.DequeueCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.DequeueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener.onArenaJoinFailure (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener.onDequeued (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener.onEnqueueError (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener.onEnqueued (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener.onKickedFromArena (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener.onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener.onPreQueueSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.IPreQueueListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.JoinPreQueueModeCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.JoinPreQueueModeCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.JoinPreQueueModeCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.ListenersCollection._invokeListeners (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.ListenersCollection._setListenerClass (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.ListenersCollection.addListener (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.ListenersCollection.addMutualListeners (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.ListenersCollection.clear (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.ListenersCollection.getListenersIterator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.ListenersCollection.hasListener (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.ListenersCollection.removeListener (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.ListenersCollection.resume (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.ListenersCollection.suspend (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.ListenersCollection — INHERITS → gui.shared.utils.listeners_collection.IListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.addFlags (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.clearFlags (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.getCtrlTypeName (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.getEnityID (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.getFlags (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.getFlagsToStrings (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.hasFlags (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.isForced (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.removeFlags (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx.setForced (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PrbCtrlRequestCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.PreQueuePermissions — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueuePermissions — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueuePermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueuePermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.entity.PreQueueSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.prb_control.entities.base.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.base.pre_queue.entity — IMPORTS → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta (Runtime module namespace reference)
- gui.prb_control.entities.base.pre_queue.entity — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.prb_control.entities.base.pre_queue.entity — IMPORTS → gui.prb_control.formatters.messages (Runtime module namespace reference)
- gui.prb_control.entities.base.pre_queue.entity — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:46Z | runtime_introspection | Read-only REPL inventory: 149 symbols and 151 relationships.
