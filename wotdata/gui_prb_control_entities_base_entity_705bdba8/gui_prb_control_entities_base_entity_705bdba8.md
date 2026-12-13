# gui.prb_control.entities.base.entity runtime API

- Module: gui.prb_control.entities.base.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:43Z
- Symbols: 102
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BaseActionsValidator", 
    "BasePrbEntity", 
    "BasePrbEntryPoint", 
    "BaseScheduler", 
    "CTRL_ENTITY_TYPE", 
    "FUNCTIONAL_FLAG", 
    "IActionsValidator", 
    "IListenersCollection", 
    "IPrbPermissions", 
    "LOG_ERROR", 
    "NotSupportedActionsValidator", 
    "NotSupportedEntity", 
    "NotSupportedEntryPoint", 
    "PrbFunctionalFlags", 
    "QUEUE_TYPE", 
    "SelectResult", 
    "ValidationResult", 
    "adisp_process", 
    "g_eventDispatcher", 
    "typing"
  ]
}

### gui.prb_control.entities.base.entity.BaseActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

### gui.prb_control.entities.base.entity.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BaseActionsValidator"
}

### gui.prb_control.entities.base.entity.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BaseActionsValidator"
}

### gui.prb_control.entities.base.entity.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BaseActionsValidator"
}

### gui.prb_control.entities.base.entity.BasePrbEntity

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

### gui.prb_control.entities.base.entity.BasePrbEntity._BasePrbEntity__showDefaultDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity._createCooldownManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.canDoActionWithoutVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.canInvite

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.canPlayerDoAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.canSwitch

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.fini

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.getCtrlType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.getIntroType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.getRequestCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.init

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.isCommander

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.isPlayerJoined

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.resetCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.restore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.setCoolDown

- Kind: method
- Signature: (self, requestType, coolDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.showDialog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.entity.BasePrbEntryPoint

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

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.canCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.canJoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.configure

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.isVisualOnly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.setAccountsToInvite

- Kind: method
- Signature: (self, accountsToInvite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.setExtData

- Kind: method
- Signature: (self, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.entity.BasePrbEntryPoint.setKeepCurrentView

- Kind: method
- Signature: (self, keepCurrentView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.entity.BaseScheduler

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

### gui.prb_control.entities.base.entity.BaseScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BaseScheduler"
}

### gui.prb_control.entities.base.entity.BaseScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.BaseScheduler"
}

### gui.prb_control.entities.base.entity.CTRL_ENTITY_TYPE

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

### gui.prb_control.entities.base.entity.FUNCTIONAL_FLAG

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

### gui.prb_control.entities.base.entity.IActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "canPlayerDoAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.entity.IActionsValidator.canPlayerDoAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.IActionsValidator"
}

### gui.prb_control.entities.base.entity.IListenersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addListener", 
    "addMutualListeners", 
    "removeListener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.entity.IListenersCollection.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.IListenersCollection"
}

### gui.prb_control.entities.base.entity.IListenersCollection.addMutualListeners

- Kind: method
- Signature: (self, mutualListeners)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.IListenersCollection"
}

### gui.prb_control.entities.base.entity.IListenersCollection.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.IListenersCollection"
}

### gui.prb_control.entities.base.entity.IPrbPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad", 
    "canExitFromQueue", 
    "canSendInvite", 
    "hasSquadArrow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.entity.IPrbPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.IPrbPermissions"
}

### gui.prb_control.entities.base.entity.IPrbPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.IPrbPermissions"
}

### gui.prb_control.entities.base.entity.IPrbPermissions.canExitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.IPrbPermissions"
}

### gui.prb_control.entities.base.entity.IPrbPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.IPrbPermissions"
}

### gui.prb_control.entities.base.entity.IPrbPermissions.hasSquadArrow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.IPrbPermissions"
}

### gui.prb_control.entities.base.entity.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.entity.NotSupportedActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

### gui.prb_control.entities.base.entity.NotSupportedActionsValidator.canPlayerDoAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.NotSupportedActionsValidator"
}

### gui.prb_control.entities.base.entity.NotSupportedEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createActionsValidator", 
    "_goToHangar"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntity", 
    "gui.shared.utils.listeners_collection.IListenersCollection"
  ]
}

### gui.prb_control.entities.base.entity.NotSupportedEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.NotSupportedEntity"
}

### gui.prb_control.entities.base.entity.NotSupportedEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.NotSupportedEntity"
}

### gui.prb_control.entities.base.entity.NotSupportedEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "create", 
    "join"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

### gui.prb_control.entities.base.entity.NotSupportedEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.NotSupportedEntryPoint"
}

### gui.prb_control.entities.base.entity.NotSupportedEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.NotSupportedEntryPoint"
}

### gui.prb_control.entities.base.entity.PrbFunctionalFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_entityFlags", 
    "_modeFlags", 
    "getEntityFlags", 
    "getFunctionalFlags", 
    "getModeFlags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.entity.PrbFunctionalFlags.getEntityFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.PrbFunctionalFlags"
}

### gui.prb_control.entities.base.entity.PrbFunctionalFlags.getFunctionalFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.PrbFunctionalFlags"
}

### gui.prb_control.entities.base.entity.PrbFunctionalFlags.getModeFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.PrbFunctionalFlags"
}

### gui.prb_control.entities.base.entity.QUEUE_TYPE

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

### gui.prb_control.entities.base.entity.SelectResult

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

### gui.prb_control.entities.base.entity.SelectResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.SelectResult"
}

### gui.prb_control.entities.base.entity.SelectResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.SelectResult"
}

### gui.prb_control.entities.base.entity.SelectResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.SelectResult"
}

### gui.prb_control.entities.base.entity.SelectResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.entity.SelectResult"
}

### gui.prb_control.entities.base.entity.SelectResult.newEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.entity.SelectResult"
}

### gui.prb_control.entities.base.entity.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.entities.base.entity.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.ValidationResult"
}

### gui.prb_control.entities.base.entity.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.ValidationResult"
}

### gui.prb_control.entities.base.entity.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.entity.ValidationResult"
}

### gui.prb_control.entities.base.entity.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.entity.ValidationResult"
}

### gui.prb_control.entities.base.entity.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.entity.ValidationResult"
}

### gui.prb_control.entities.base.entity.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.entity.ValidationResult"
}

### gui.prb_control.entities.base.entity.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.entity.g_eventDispatcher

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

- gui.prb_control.entities.base.entity.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.entity.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.entity.BaseActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.entity.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity._BasePrbEntity__showDefaultDialog (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity._createCooldownManager (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.canDoActionWithoutVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.canInvite (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.canSwitch (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.getIntroType (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.getRequestCtx (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.invalidate (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.isActive (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.isInCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.request (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.resetCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.restore (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.setCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.showDialog (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntity — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.entity.BasePrbEntity — INHERITS → gui.prb_control.entities.base.entity.PrbFunctionalFlags (Runtime class __bases__)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntryPoint.canCreate (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntryPoint.canJoin (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntryPoint.configure (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntryPoint.isVisualOnly (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntryPoint.setAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntryPoint.setExtData (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.entity.BasePrbEntryPoint.setKeepCurrentView (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BasePrbEntryPoint — INHERITS → gui.prb_control.entities.base.entity.PrbFunctionalFlags (Runtime class __bases__)
- gui.prb_control.entities.base.entity.BaseScheduler — DECLARES_METHOD → gui.prb_control.entities.base.entity.BaseScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BaseScheduler — DECLARES_METHOD → gui.prb_control.entities.base.entity.BaseScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.base.entity.BaseScheduler — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.prb_control.entities.base.entity.CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.entity.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.base.entity.IActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.entity.IActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.entity.IActionsValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.entity.IListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.entity.IListenersCollection.addListener (Runtime class dictionary)
- gui.prb_control.entities.base.entity.IListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.entity.IListenersCollection.addMutualListeners (Runtime class dictionary)
- gui.prb_control.entities.base.entity.IListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.entity.IListenersCollection.removeListener (Runtime class dictionary)
- gui.prb_control.entities.base.entity.IListenersCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.entity.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.entity.IPrbPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.entity.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.entity.IPrbPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.entity.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.entity.IPrbPermissions.canExitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.entity.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.entity.IPrbPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.entity.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.entity.IPrbPermissions.hasSquadArrow (Runtime class dictionary)
- gui.prb_control.entities.base.entity.IPrbPermissions — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.entity.NotSupportedActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.entity.NotSupportedActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.entity.NotSupportedActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.entity.NotSupportedEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.NotSupportedEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.entity.NotSupportedEntity — DECLARES_METHOD → gui.prb_control.entities.base.entity.NotSupportedEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.base.entity.NotSupportedEntity — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntity (Runtime class __bases__)
- gui.prb_control.entities.base.entity.NotSupportedEntity — INHERITS → gui.shared.utils.listeners_collection.IListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.base.entity.NotSupportedEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.entity.NotSupportedEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.entity.NotSupportedEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.entity.NotSupportedEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.entity.NotSupportedEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.entity.PrbFunctionalFlags — DECLARES_METHOD → gui.prb_control.entities.base.entity.PrbFunctionalFlags.getEntityFlags (Runtime class dictionary)
- gui.prb_control.entities.base.entity.PrbFunctionalFlags — DECLARES_METHOD → gui.prb_control.entities.base.entity.PrbFunctionalFlags.getFunctionalFlags (Runtime class dictionary)
- gui.prb_control.entities.base.entity.PrbFunctionalFlags — DECLARES_METHOD → gui.prb_control.entities.base.entity.PrbFunctionalFlags.getModeFlags (Runtime class dictionary)
- gui.prb_control.entities.base.entity.PrbFunctionalFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.base.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.base.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.base.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.entity.SelectResult — DECLARES_PROPERTY → gui.prb_control.entities.base.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.base.entity.SelectResult — DECLARES_PROPERTY → gui.prb_control.entities.base.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.base.entity.SelectResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.entity.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.entity.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.entity.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.entity.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.entity.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.entity.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.entity.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.entity.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.base.entity.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.entity.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.base.entity.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.entity.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.base.entity.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.base.entity — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:43Z | runtime_introspection | Read-only REPL inventory: 102 symbols and 101 relationships.
