# gui.prb_control.entities.base.unit.entity runtime API

- Module: gui.prb_control.entities.base.unit.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:48Z
- Symbols: 460
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.unit.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "BasePrbEntity", 
    "BasePrbEntryPoint", 
    "BaseUnitEntity", 
    "BigWorld", 
    "CTRL_ENTITY_TYPE", 
    "ClientUnit", 
    "DynamicRosterSettings", 
    "FUNCTIONAL_FLAG", 
    "IItemsCache", 
    "INV_ID_CLEAR_VEHICLE", 
    "IUnitIntroListener", 
    "IUnitListener", 
    "IUnitPermissions", 
    "JoinUnitModeCtx", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "ListenersCollection", 
    "NotSupportedActionsValidator", 
    "REQUEST_COOLDOWN", 
    "REQ_CRITERIA", 
    "SetReadyUnitCtx", 
    "SetVehicleUnitCtx", 
    "SoftException", 
    "TYPE_CHECKING", 
    "UNIT_ROLE", 
    "UNIT_SLOT", 
    "UnitActionsHandler", 
    "UnitActionsValidator", 
    "UnitBrowserEntity", 
    "UnitBrowserEntryPoint", 
    "UnitCooldownManager", 
    "UnitEntity", 
    "UnitEntryPoint", 
    "UnitIntroEntity", 
    "UnitIntroEntryPoint", 
    "UnitIntroPermissions", 
    "UnitPermissions", 
    "UnitRequestProcessor", 
    "UnitVehiclesWatcher", 
    "VEHICLE_CLASS_INDICES", 
    "ValidationResult", 
    "_UnitEntity", 
    "_UnitIntroEntity", 
    "_UnitIntroEntryPoint", 
    "account_helpers", 
    "cgi", 
    "core_vehicles", 
    "dependency", 
    "findFirst", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "g_playerEvents", 
    "g_prbCtrlEvents", 
    "lobbyHeaderNavigationPossibleCheck", 
    "passCensor", 
    "prb_getters", 
    "rally_dialog_meta", 
    "settings", 
    "time", 
    "time_utils", 
    "unit_items"
  ]
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity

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

### gui.prb_control.entities.base.unit.entity.BasePrbEntity._BasePrbEntity__showDefaultDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity._createCooldownManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.canDoActionWithoutVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.canInvite

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.canPlayerDoAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.canSwitch

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.fini

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.getCtrlType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.getIntroType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.getRequestCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.init

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.isCommander

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.isPlayerJoined

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.resetCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.restore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.setCoolDown

- Kind: method
- Signature: (self, requestType, coolDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.showDialog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint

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

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.canCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.canJoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.configure

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.isVisualOnly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.setAccountsToInvite

- Kind: method
- Signature: (self, accountsToInvite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.setExtData

- Kind: method
- Signature: (self, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.setKeepCurrentView

- Kind: method
- Signature: (self, keepCurrentView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "doLeadershipNotificationShown", 
    "fini", 
    "getCandidates", 
    "getCensoredComment", 
    "getComment", 
    "getCtrlType", 
    "getExtra", 
    "getFlags", 
    "getMembers", 
    "getPermissions", 
    "getPlayerInfo", 
    "getPlayers", 
    "getReadyStates", 
    "getRoster", 
    "getRosterSettings", 
    "getRosterType", 
    "getShowLeadershipNotification", 
    "getSlotState", 
    "getSlotsIterator", 
    "getStats", 
    "getUnit", 
    "getUnitFullData", 
    "getVehiclesInfo", 
    "init", 
    "initEvents", 
    "invalidateSelectedVehicles", 
    "validateLevels"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntity"
  ]
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.doLeadershipNotificationShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getCandidates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getCensoredComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getCtrlType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getExtra

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getFlags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getMembers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getPlayerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getPlayers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getReadyStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getRoster

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getRosterType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getShowLeadershipNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getSlotState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getSlotsIterator

- Kind: method
- Signature: (self, unitMgrID, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getUnitFullData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getVehiclesInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.initEvents

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.invalidateSelectedVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.BaseUnitEntity.validateLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.BaseUnitEntity"
}

### gui.prb_control.entities.base.unit.entity.CTRL_ENTITY_TYPE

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

### gui.prb_control.entities.base.unit.entity.ClientUnit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "_addPlayer", 
    "_changePlayerRole", 
    "_clearVehicle", 
    "_closeSlot", 
    "_delProfileVehicle", 
    "_giveLeadership", 
    "_openSlot", 
    "_removePlayer", 
    "_setEstimatedTimeInQueue", 
    "_setProfileVehicle", 
    "_setReadyMask", 
    "_setUnitFlags", 
    "_setVehicle", 
    "_setVehicleList", 
    "_unpackPlayer", 
    "_unpackVehicleDict", 
    "arePlayersReady", 
    "clearAutoSearchFlags", 
    "destroy", 
    "getComment", 
    "getCreator", 
    "getCreatorDBID", 
    "getEstimatedTimeInQueue", 
    "getExtra", 
    "getFlags", 
    "getFreeSlots", 
    "getLegionarySlots", 
    "getMemberVehicles", 
    "getMembers", 
    "getModalTimestamp", 
    "getPlayer", 
    "getPlayerSlotIdx", 
    "getPlayerSlots", 
    "getPlayers", 
    "getPrebattleType", 
    "getProfiles", 
    "getReadyMask", 
    "getRoster", 
    "getRosterTypeID", 
    "getSelectedVehicleLevels", 
    "getVehicles", 
    "isEvent", 
    "isOccupied", 
    "isPlayerReadyInSlot", 
    "isPrebattlesSquad", 
    "isRosterSet", 
    "isSlotClosed", 
    "isSlotDisabled", 
    "isSlotFree", 
    "isSquad", 
    "lock", 
    "removeAutoSearchFlags", 
    "setAutoSearchFlags", 
    "setComment", 
    "setModalTimestamp", 
    "unlock", 
    "unpackOps", 
    "updateUnitExtras"
  ], 
  "bases": [
    "UnitBase.UnitBase"
  ]
}

### gui.prb_control.entities.base.unit.entity.ClientUnit._addPlayer

- Kind: method
- Signature: (self, accountDBID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit._changePlayerRole

- Kind: method
- Signature: (self, accountDBID, roleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit._clearVehicle

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit._closeSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit._delProfileVehicle

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit._giveLeadership

- Kind: method
- Signature: (self, newLeaderDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit._openSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit._removePlayer

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit._setEstimatedTimeInQueue

- Kind: method
- Signature: (self, estimatedTimeInQueue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit._setProfileVehicle

- Kind: method
- Signature: (self, accountDBID, vehCompDescr, vehOutfitCD, seasonType, marksOnGun, prestigeLevel, stFrags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit._setReadyMask

- Kind: method
- Signature: (self, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit._setUnitFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit._setVehicle

- Kind: method
- Signature: (self, accountDBID, vehTypeCompDescr, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit._setVehicleList

- Kind: method
- Signature: (self, accountDBID, vehShortList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit._unpackPlayer

- Kind: method
- Signature: (self, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit._unpackVehicleDict

- Kind: method
- Signature: (self, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.arePlayersReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.clearAutoSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getCreator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getCreatorDBID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getEstimatedTimeInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getFreeSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getLegionarySlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getMemberVehicles

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getModalTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getPlayer

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getPlayerSlotIdx

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getPlayerSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getProfiles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getReadyMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getRoster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getRosterTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getSelectedVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.isEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.isOccupied

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.isPlayerReadyInSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.isPrebattlesSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.isRosterSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.isSlotClosed

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.isSlotDisabled

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.isSlotFree

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.isSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.lock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.removeAutoSearchFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.setAutoSearchFlags

- Kind: method
- Signature: (self, accountDBID, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.setComment

- Kind: method
- Signature: (self, strComment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.setModalTimestamp

- Kind: method
- Signature: (self, serverTimestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.unlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.unpackOps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.ClientUnit.updateUnitExtras

- Kind: method
- Signature: (self, updateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ClientUnit"
}

### gui.prb_control.entities.base.unit.entity.DynamicRosterSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_extractSettings"
  ], 
  "bases": [
    "gui.prb_control.items.unit_items.UnitRosterSettings"
  ]
}

### gui.prb_control.entities.base.unit.entity.DynamicRosterSettings._extractSettings

- Kind: method
- Signature: (self, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.DynamicRosterSettings"
}

### gui.prb_control.entities.base.unit.entity.FUNCTIONAL_FLAG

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

### gui.prb_control.entities.base.unit.entity.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.prb_control.entities.base.unit.entity.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.entity.IItemsCache"
}

### gui.prb_control.entities.base.unit.entity.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IItemsCache"
}

### gui.prb_control.entities.base.unit.entity.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IItemsCache"
}

### gui.prb_control.entities.base.unit.entity.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.entity.IItemsCache"
}

### gui.prb_control.entities.base.unit.entity.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IItemsCache"
}

### gui.prb_control.entities.base.unit.entity.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IItemsCache"
}

### gui.prb_control.entities.base.unit.entity.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.entity.IItemsCache"
}

### gui.prb_control.entities.base.unit.entity.INV_ID_CLEAR_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.entities.base.unit.entity.IUnitIntroListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onUnitAutoSearchFinished", 
    "onUnitAutoSearchStarted", 
    "onUnitAutoSearchSuccess", 
    "onUnitBrowserErrorReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.prb_control.entities.base.unit.entity.IUnitIntroListener.onUnitAutoSearchFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitIntroListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitIntroListener.onUnitAutoSearchStarted

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitIntroListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitIntroListener.onUnitAutoSearchSuccess

- Kind: method
- Signature: (self, acceptDelta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitIntroListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitIntroListener.onUnitBrowserErrorReceived

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitIntroListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "onUnitCurfewChanged", 
    "onUnitErrorReceived", 
    "onUnitExtraChanged", 
    "onUnitFlagsChanged", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerEnterOrLeaveArena", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerNoLongerCreator", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerProfileVehicleChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged", 
    "onUnitPlayerStateChanged", 
    "onUnitPlayerVehDictChanged", 
    "onUnitPlayersListChanged", 
    "onUnitRejoin", 
    "onUnitRosterChanged", 
    "onUnitSearchFlagsChanged", 
    "onUnitSettingChanged", 
    "onUnitSizeChanged", 
    "onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
  ]
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitCurfewChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitErrorReceived

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitExtraChanged

- Kind: method
- Signature: (self, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerAdded

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerBecomeCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerEnterOrLeaveArena

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerNoLongerCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerOnlineStatusChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerProfileVehicleChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerRolesChanged

- Kind: method
- Signature: (self, pInfo, pPermissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerVehDictChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitRejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitSearchFlagsChanged

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitSettingChanged

- Kind: method
- Signature: (self, opCode, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitListener"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "canAssignToSlot", 
    "canChangeClosedSlots", 
    "canChangeComment", 
    "canChangeConsumables", 
    "canChangeLeadership", 
    "canChangeRosters", 
    "canChangeUnitState", 
    "canKick", 
    "canLead", 
    "canReassignToSlot", 
    "canSetReady", 
    "canSetVehicle", 
    "canStartAutoSearch", 
    "canStartBattleQueue", 
    "canStealLeadership", 
    "canStopAutoSearch", 
    "canStopBattleQueue", 
    "isCommander"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canAssignToSlot

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeClosedSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeRosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeUnitState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canKick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canLead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canReassignToSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canSetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canSetVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStartAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStartBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStealLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStopAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStopBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.IUnitPermissions.isCommander

- Kind: method
- Signature: (cls, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.JoinUnitModeCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.base.unit.entity.JoinUnitModeCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.JoinUnitModeCtx"
}

### gui.prb_control.entities.base.unit.entity.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.unit.entity.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.unit.entity.ListenersCollection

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

### gui.prb_control.entities.base.unit.entity.ListenersCollection._invokeListeners

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ListenersCollection"
}

### gui.prb_control.entities.base.unit.entity.ListenersCollection._setListenerClass

- Kind: method
- Signature: (self, listenerClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ListenersCollection"
}

### gui.prb_control.entities.base.unit.entity.ListenersCollection.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ListenersCollection"
}

### gui.prb_control.entities.base.unit.entity.ListenersCollection.addMutualListeners

- Kind: method
- Signature: (self, mutualListeners)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ListenersCollection"
}

### gui.prb_control.entities.base.unit.entity.ListenersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ListenersCollection"
}

### gui.prb_control.entities.base.unit.entity.ListenersCollection.getListenersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ListenersCollection"
}

### gui.prb_control.entities.base.unit.entity.ListenersCollection.hasListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ListenersCollection"
}

### gui.prb_control.entities.base.unit.entity.ListenersCollection.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ListenersCollection"
}

### gui.prb_control.entities.base.unit.entity.ListenersCollection.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ListenersCollection"
}

### gui.prb_control.entities.base.unit.entity.ListenersCollection.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ListenersCollection"
}

### gui.prb_control.entities.base.unit.entity.NotSupportedActionsValidator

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

### gui.prb_control.entities.base.unit.entity.NotSupportedActionsValidator.canPlayerDoAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.NotSupportedActionsValidator"
}

### gui.prb_control.entities.base.unit.entity.REQUEST_COOLDOWN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 86, 
  "attribute_names": [
    "ABILITIES", 
    "ANONYMIZER", 
    "APPLY_ADDITIONAL_XP", 
    "BADGES", 
    "BLUEPRINTS_CONVERT_SALE", 
    "BPF_COMMAND", 
    "BPF_SEEN", 
    "BUY_BATTLE_PASS", 
    "BUY_BATTLE_PASS_LEVELS", 
    "CALL_GM_METHOD", 
    "CHANGE_EVENT_ENQUEUE_DATA", 
    "CLIENT_LOG_UX_DATA_COOLDOWN", 
    "CLIENT_LOG_XMPP_DATA_COOLDOWN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGES_CHEAT", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FREE_XP_CONV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_REMOVE_ONBOARDING", 
    "CMD_SELLING", 
    "CMD_TMAN_RESTORE", 
    "COMPLEX_OPERATION", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "DISMOUNT_ENHANCEMENT", 
    "EQUIP_ENHANCEMENT", 
    "EQUIP_OPTDEV", 
    "FILL_ALL_TANKMEN_SKILLS", 
    "FLUSH_RELATIONS", 
    "FL_REWARD", 
    "GM_KEEP_ALIVE", 
    "LOOTBOX", 
    "LOOTBOX_REROLL", 
    "MAKE_DENUNCIATION", 
    "MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "NATION_CHANGE", 
    "PAWN_FREE_AWARD_LIST", 
    "PLAYERS_GLOBAL_RATING", 
    "PLAYER_CLAN_INFO", 
    "PLAYER_DOSSIER", 
    "PLAYER_GLOBAL_RATING", 
    "POST_PROGRESSION_BASE", 
    "POST_PROGRESSION_CELL", 
    "PREBATTLE_CREATION", 
    "PREBATTLE_INVITES", 
    "PREBATTLE_JOIN", 
    "PREBATTLE_NOT_READY", 
    "PREBATTLE_TEAM_NOT_READY", 
    "PREFERRED_MAPS", 
    "RECEIVE_OFFER_GIFT", 
    "RECEIVE_OFFER_GIFT_MULTIPLE", 
    "REPAIR_VEHICLE", 
    "REQUEST_CHAT_TOKEN", 
    "REQUEST_TOKEN", 
    "REQUEST_WEB_TOKEN", 
    "RESET_ALL_TANKMEN_SKILLS", 
    "RUN_QUEST", 
    "SEND_INVITATION_COOLDOWN", 
    "SET_ACHIEVEMENTS20_LAYOUT", 
    "SET_OFFER_BANNER_SEEN", 
    "SET_VIVOX_PRESENCE", 
    "SINGLE_TOKEN", 
    "SYNC_GIFTS", 
    "TANKMAN_RESPECIALIZE", 
    "UNIT_BROWSER_REFRESH", 
    "UNIT_CHANGE_FLAGS", 
    "UNIT_SET_READY", 
    "UNIT_UPDATE_EXTRAS", 
    "UPDATE_IN_BATTLE_PLAYER_RELATIONS", 
    "VEHICLE_BAN_SELECTION", 
    "VEHICLE_IN_BATTLE_SWITCH", 
    "WATCH_REPLAY"
  ], 
  "bases": []
}

### gui.prb_control.entities.base.unit.entity.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.REQ_CRITERIA"
}

### gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.REQ_CRITERIA"
}

### gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.REQ_CRITERIA"
}

### gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.REQ_CRITERIA"
}

### gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.REQ_CRITERIA"
}

### gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.REQ_CRITERIA"
}

### gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.REQ_CRITERIA"
}

### gui.prb_control.entities.base.unit.entity.SetReadyUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SetReadyUnitCtx__isReady", 
    "getRequestType", 
    "isReady", 
    "resetVehicle"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.base.unit.entity.SetReadyUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.SetReadyUnitCtx"
}

### gui.prb_control.entities.base.unit.entity.SetReadyUnitCtx.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.SetReadyUnitCtx"
}

### gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_SetVehicleUnitCtx__vehInvID", 
    "_SetVehicleUnitCtx__vehTypeCD", 
    "getRequestType", 
    "getVehInvID", 
    "getVehTypeCD", 
    "setReady"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx"
}

### gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx.getVehInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx"
}

### gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx.getVehTypeCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx"
}

### gui.prb_control.entities.base.unit.entity.SoftException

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

### gui.prb_control.entities.base.unit.entity.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.prb_control.entities.base.unit.entity.UNIT_ROLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ADD_REMOVE_MEMBERS", 
    "AUTO_SEARCH", 
    "CAN_LEAD", 
    "CAN_USE_BOOST_EQUIPMENTS", 
    "CAN_USE_EXTRA_EQUIPMENTS", 
    "CHANGE_LEADERSHIP", 
    "CHANGE_ROSTER", 
    "COMMANDER_UPDATES", 
    "CREATOR", 
    "DEFAULT", 
    "INVITED", 
    "INVITE_KICK_PLAYERS", 
    "IN_ARENA", 
    "IN_AUTO_SEARCH", 
    "LEGIONARY", 
    "MANAGER", 
    "NON_IDLE", 
    "NO_LEGIONARY_CANDIDATES", 
    "OFFLINE", 
    "PRE_ARENA", 
    "SELF_ONLY", 
    "SELF_UNLOCKED", 
    "SOCIAL_ROLES", 
    "START_STOP_BATTLE"
  ], 
  "bases": []
}

### gui.prb_control.entities.base.unit.entity.UNIT_SLOT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ANY", 
    "REMOVE"
  ], 
  "bases": []
}

### gui.prb_control.entities.base.unit.entity.UnitActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_canDoAutoSearch", 
    "execute", 
    "executeFini", 
    "executeInit"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
  ]
}

### gui.prb_control.entities.base.unit.entity.UnitActionsHandler._canDoAutoSearch

- Kind: method
- Signature: (self, unit, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsHandler"
}

### gui.prb_control.entities.base.unit.entity.UnitActionsHandler.execute

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsHandler"
}

### gui.prb_control.entities.base.unit.entity.UnitActionsHandler.executeFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsHandler"
}

### gui.prb_control.entities.base.unit.entity.UnitActionsHandler.executeInit

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsHandler"
}

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createPlayerValidator", 
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator", 
    "getLevelsValidator", 
    "getPlayerValidator", 
    "getSlotsValidator", 
    "getStateValidator", 
    "getVehiclesValidator", 
    "validateStateToStartBattle"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createLevelsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createPlayerValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getLevelsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getPlayerValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getSlotsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getStateValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getVehiclesValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.entity.UnitActionsValidator.validateStateToStartBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitActionsValidator"
}

### gui.prb_control.entities.base.unit.entity.UnitBrowserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "canKeepMode", 
    "getBrowser", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
  ]
}

### gui.prb_control.entities.base.unit.entity.UnitBrowserEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitBrowserEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitBrowserEntity.getBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitBrowserEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitBrowserEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitBrowserEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint"
  ]
}

### gui.prb_control.entities.base.unit.entity.UnitCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDefaultCoolDown"
  ], 
  "bases": [
    "gui.prb_control.entities.base.cooldown.PrbCooldownManager"
  ]
}

### gui.prb_control.entities.base.unit.entity.UnitCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitCooldownManager"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 100, 
  "attribute_names": [
    "_addClientUnitListeners", 
    "_assign", 
    "_buildPermissions", 
    "_clearVehicle", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createCooldownManager", 
    "_createRequestProcessor", 
    "_createRosterSettings", 
    "_createVehicelsWatcher", 
    "_doStartBattleRequest", 
    "_doStopBattleRequest", 
    "_getRequestHandlers", 
    "_getRequestProcessor", 
    "_getTimeLeftInIdle", 
    "_isInCoolDown", 
    "_reassign", 
    "_removeClientUnitListeners", 
    "_resetPlayerReadiness", 
    "_setReady", 
    "_setVehicle", 
    "_switchActionsValidator", 
    "_switchRosterSettings", 
    "_unassign", 
    "addListener", 
    "assign", 
    "changeComment", 
    "changeDivision", 
    "changeOpened", 
    "closeSlot", 
    "doAction", 
    "doAutoSearch", 
    "doBattleQueue", 
    "doLeadershipNotificationShown", 
    "exitFromQueue", 
    "fini", 
    "getCandidates", 
    "getCensoredComment", 
    "getComment", 
    "getConfirmDialogMeta", 
    "getCooldownTime", 
    "getExtra", 
    "getFlags", 
    "getID", 
    "getMembers", 
    "getPermissions", 
    "getPlayerInfo", 
    "getPlayers", 
    "getReadyStates", 
    "getRoster", 
    "getRosterType", 
    "getShowLeadershipNotification", 
    "getSlotState", 
    "getStats", 
    "getUnit", 
    "getVehiclesInfo", 
    "giveLeadership", 
    "hasLockedState", 
    "init", 
    "initEvents", 
    "invite", 
    "isDynamic", 
    "isInQueue", 
    "isPlayerJoined", 
    "isVehiclesReadyToBattle", 
    "kick", 
    "leave", 
    "lock", 
    "rejoin", 
    "resetPlayerReadiness", 
    "resetPlayerState", 
    "restore", 
    "setPlayerReady", 
    "setReserve", 
    "setRostersSlots", 
    "setVehicle", 
    "setVehicleList", 
    "showGUI", 
    "togglePlayerReadyAction", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitFlagsChanged", 
    "unit_onUnitMembersListChanged", 
    "unit_onUnitPlayerAdded", 
    "unit_onUnitPlayerInfoChanged", 
    "unit_onUnitPlayerProfileVehicleChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitPlayerVehDictChanged", 
    "unit_onUnitPlayersListChanged", 
    "unit_onUnitReadyMaskChanged", 
    "unit_onUnitRosterChanged", 
    "unit_onUnitSearchFlagsChanged", 
    "unit_onUnitSettingChanged", 
    "unit_onUnitSizeChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged", 
    "validateLevels"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitEntity"
  ]
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._addClientUnitListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._buildPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._clearVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._createCooldownManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._createRequestProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._createRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._createVehicelsWatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._doStartBattleRequest

- Kind: method
- Signature: (self, ctx, flags, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._doStopBattleRequest

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._getRequestHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._getRequestProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._getTimeLeftInIdle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._isInCoolDown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._reassign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._removeClientUnitListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._resetPlayerReadiness

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._setReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._switchActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._switchRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity._unassign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.changeComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.changeDivision

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.changeOpened

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.closeSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.doAutoSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.doBattleQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.doLeadershipNotificationShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getCandidates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getCensoredComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getCooldownTime

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getExtra

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getFlags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getMembers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getPlayerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getPlayers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getReadyStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getRoster

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getRosterType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getShowLeadershipNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getSlotState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.getVehiclesInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.giveLeadership

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.initEvents

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.invite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.isDynamic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.isPlayerJoined

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.isVehiclesReadyToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.kick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.lock

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.resetPlayerReadiness

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.restore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.setPlayerReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.setReserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.setRostersSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.setVehicleList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.togglePlayerReadyAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitExtraChanged

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitFlagsChanged

- Kind: method
- Signature: (self, prevFlags, nextFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerAdded

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerProfileVehicleChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerRemoved

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerVehDictChanged

- Kind: method
- Signature: (self, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitReadyMaskChanged

- Kind: method
- Signature: (self, prevMask, nextMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitSearchFlagsChanged

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitSettingChanged

- Kind: method
- Signature: (self, opCode, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitVehicleChanged

- Kind: method
- Signature: (self, dbID, vehInvID, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntity.validateLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntity"
}

### gui.prb_control.entities.base.unit.entity.UnitEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_doCreate", 
    "create", 
    "join", 
    "select", 
    "setAccountsToInvite"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

### gui.prb_control.entities.base.unit.entity.UnitEntryPoint._doCreate

- Kind: method
- Signature: (self, unitMgr, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.UnitEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.UnitEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.UnitEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.UnitEntryPoint.setAccountsToInvite

- Kind: method
- Signature: (self, accountsToInvite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.UnitIntroEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
  ]
}

### gui.prb_control.entities.base.unit.entity.UnitIntroEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint"
  ]
}

### gui.prb_control.entities.base.unit.entity.UnitIntroPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
  ]
}

### gui.prb_control.entities.base.unit.entity.UnitIntroPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitIntroPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitIntroPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitIntroPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "canAssignToSlot", 
    "canChangeClosedSlots", 
    "canChangeComment", 
    "canChangeConsumables", 
    "canChangeLeadership", 
    "canChangeRosters", 
    "canChangeUnitState", 
    "canChangeVehicle", 
    "canCreateSquad", 
    "canKick", 
    "canLead", 
    "canReassignToSlot", 
    "canSendInvite", 
    "canSetReady", 
    "canSetVehicle", 
    "canStartAutoSearch", 
    "canStartBattleQueue", 
    "canStealLeadership", 
    "canStopAutoSearch", 
    "canStopBattleQueue", 
    "isCommander"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
  ]
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canAssignToSlot

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeClosedSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeRosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeUnitState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canKick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canLead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canReassignToSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canSetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canSetVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canStartAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canStartBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canStealLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canStopAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.canStopBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitPermissions.isCommander

- Kind: method
- Signature: (cls, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitPermissions"
}

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_UnitRequestProcessor__entity", 
    "_UnitRequestProcessor__requests", 
    "_onResponseReceived", 
    "_sendNextRequest", 
    "_sendRequest", 
    "doRawRequest", 
    "doRequest", 
    "doRequestChain", 
    "fini", 
    "init", 
    "unitMgr_onUnitErrorReceived", 
    "unitMgr_onUnitResponseReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IUnitRequestProcessor"
  ]
}

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor._onResponseReceived

- Kind: method
- Signature: (self, requestID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor._sendNextRequest

- Kind: method
- Signature: (self, ctx, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor._sendRequest

- Kind: method
- Signature: (self, ctx, methodName, chain, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.doRawRequest

- Kind: method
- Signature: (self, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.doRequest

- Kind: method
- Signature: (self, ctx, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.doRequestChain

- Kind: method
- Signature: (self, ctx, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.unitMgr_onUnitErrorReceived

- Kind: method
- Signature: (self, requestID, unitMgrID, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

### gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.unitMgr_onUnitResponseReceived

- Kind: method
- Signature: (self, requestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitRequestProcessor"
}

### gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_UnitVehiclesWatcher__onIgrRoomChanged", 
    "_UnitVehiclesWatcher__onRentUpdated", 
    "_UnitVehiclesWatcher__onVehiclesUpdated", 
    "fini", 
    "igrCtrl", 
    "init", 
    "itemsCache", 
    "rentals", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher._UnitVehiclesWatcher__onIgrRoomChanged

- Kind: method
- Signature: (self, roomType, xpFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher"
}

### gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher._UnitVehiclesWatcher__onRentUpdated

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher"
}

### gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher._UnitVehiclesWatcher__onVehiclesUpdated

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher"
}

### gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher"
}

### gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher"
}

### gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher.validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher"
}

### gui.prb_control.entities.base.unit.entity.ValidationResult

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

### gui.prb_control.entities.base.unit.entity.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ValidationResult"
}

### gui.prb_control.entities.base.unit.entity.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ValidationResult"
}

### gui.prb_control.entities.base.unit.entity.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity.ValidationResult"
}

### gui.prb_control.entities.base.unit.entity.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.entity.ValidationResult"
}

### gui.prb_control.entities.base.unit.entity.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.entity.ValidationResult"
}

### gui.prb_control.entities.base.unit.entity.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.entity.ValidationResult"
}

### gui.prb_control.entities.base.unit.entity._UnitEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_buildFlags", 
    "_buildPlayerInfo", 
    "_buildStats", 
    "_createRosterSettings", 
    "fini", 
    "getEntityType", 
    "getRosterSettings", 
    "getSlotsIterator", 
    "getUnitFullData", 
    "invalidateSelectedVehicles", 
    "isCommander", 
    "isParentControlActivated", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.BaseUnitEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

### gui.prb_control.entities.base.unit.entity._UnitEntity._buildFlags

- Kind: method
- Signature: (self, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitEntity._buildPlayerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitEntity._buildStats

- Kind: method
- Signature: (self, unitMgrID, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitEntity._createRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitEntity.getRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitEntity.getSlotsIterator

- Kind: method
- Signature: (self, unitMgrID, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitEntity.getUnitFullData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitEntity.invalidateSelectedVehicles

- Kind: method
- Signature: (self, vehInvCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitEntity.isCommander

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitEntity.isParentControlActivated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_createActionsValidator", 
    "_createRosterSettings", 
    "_getUnit", 
    "_goToHangar", 
    "_loadUnit", 
    "_showWindow", 
    "_unloadUnit", 
    "canKeepMode", 
    "fini", 
    "getConfirmDialogMeta", 
    "getPermissions", 
    "getPlayerInfo", 
    "getUnit", 
    "init", 
    "isPlayerJoined", 
    "leave", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitEntity"
  ]
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity._createRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity._getUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity._loadUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity._showWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity._unloadUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.getPlayerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.getUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.isPlayerJoined

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint"
}

### gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint"
}

### gui.prb_control.entities.base.unit.entity.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.unit.entity.g_currentVehicle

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

### gui.prb_control.entities.base.unit.entity.g_eventDispatcher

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

### gui.prb_control.entities.base.unit.entity.g_playerEvents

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

### gui.prb_control.entities.base.unit.entity.lobbyHeaderNavigationPossibleCheck

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.unit.entity.passCensor

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity._BasePrbEntity__showDefaultDialog (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity._createCooldownManager (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.canDoActionWithoutVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.canInvite (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.canSwitch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.getIntroType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.getRequestCtx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.invalidate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.isActive (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.isInCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.request (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.resetCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.restore (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.setCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.showDialog (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.BasePrbEntity — INHERITS → gui.prb_control.entities.base.entity.PrbFunctionalFlags (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.canCreate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.canJoin (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.configure (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.isVisualOnly (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.setAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.setExtData (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint.setKeepCurrentView (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BasePrbEntryPoint — INHERITS → gui.prb_control.entities.base.entity.PrbFunctionalFlags (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.doLeadershipNotificationShown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getCandidates (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getCensoredComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getExtra (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getMembers (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getPlayers (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getReadyStates (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getRoster (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getRosterType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getShowLeadershipNotification (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getSlotState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getSlotsIterator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getStats (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getUnit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getUnitFullData (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.initEvents (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.invalidateSelectedVehicles (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.BaseUnitEntity.validateLevels (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.BaseUnitEntity — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntity (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit._addPlayer (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit._changePlayerRole (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit._clearVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit._closeSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit._delProfileVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit._giveLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit._openSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit._removePlayer (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit._setEstimatedTimeInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit._setProfileVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit._setReadyMask (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit._setUnitFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit._setVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit._setVehicleList (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit._unpackPlayer (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit._unpackVehicleDict (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.arePlayersReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.clearAutoSearchFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.destroy (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getCreator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getCreatorDBID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getEstimatedTimeInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getExtra (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getFreeSlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getLegionarySlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getMemberVehicles (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getMembers (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getModalTimestamp (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getPlayer (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getPlayerSlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getPlayerSlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getPlayers (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getPrebattleType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getProfiles (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getReadyMask (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getRoster (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getRosterTypeID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getSelectedVehicleLevels (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.getVehicles (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.isEvent (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.isOccupied (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.isPlayerReadyInSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.isPrebattlesSquad (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.isRosterSet (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.isSlotClosed (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.isSlotDisabled (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.isSlotFree (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.isSquad (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.lock (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.removeAutoSearchFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.setAutoSearchFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.setComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.setModalTimestamp (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.unlock (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.unpackOps (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ClientUnit.updateUnitExtras (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ClientUnit — INHERITS → UnitBase.UnitBase (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.DynamicRosterSettings — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.DynamicRosterSettings._extractSettings (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.DynamicRosterSettings — INHERITS → gui.prb_control.items.unit_items.UnitRosterSettings (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IItemsCache.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IItemsCache.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IItemsCache.update (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.entity.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prb_control.entities.base.unit.entity.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.entity.IItemsCache.items (Runtime property descriptor)
- gui.prb_control.entities.base.unit.entity.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.entity.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.entities.base.unit.entity.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.IUnitIntroListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitIntroListener.onUnitAutoSearchFinished (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitIntroListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitIntroListener.onUnitAutoSearchStarted (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitIntroListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitIntroListener.onUnitAutoSearchSuccess (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitIntroListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitIntroListener.onUnitBrowserErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitIntroListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitCurfewChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerNoLongerCreator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitPlayersListChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitRejoin (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitSizeChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitListener.onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitIntroListener (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeClosedSlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeRosters (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canChangeUnitState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canLead (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canSetReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStartAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStartBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStopAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.canStopBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.IUnitPermissions.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.IUnitPermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.JoinUnitModeCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.JoinUnitModeCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.JoinUnitModeCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ListenersCollection._invokeListeners (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ListenersCollection._setListenerClass (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ListenersCollection.addListener (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ListenersCollection.addMutualListeners (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ListenersCollection.clear (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ListenersCollection.getListenersIterator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ListenersCollection.hasListener (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ListenersCollection.removeListener (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ListenersCollection.resume (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ListenersCollection.suspend (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ListenersCollection — INHERITS → gui.shared.utils.listeners_collection.IListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.NotSupportedActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.NotSupportedActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.NotSupportedActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.SetReadyUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.SetReadyUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.SetReadyUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.SetReadyUnitCtx.isReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.SetReadyUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx.getVehInvID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx.getVehTypeCD (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.SetVehicleUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitActionsHandler._canDoAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitActionsHandler.executeFini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsHandler — INHERITS → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getStateValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitActionsValidator.getVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitActionsValidator.validateStateToStartBattle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitBrowserEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitBrowserEntity.getBrowser (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitBrowserEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitBrowserEntity — INHERITS → gui.prb_control.entities.base.unit.entity._UnitIntroEntity (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitCooldownManager — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitCooldownManager — INHERITS → gui.prb_control.entities.base.cooldown.PrbCooldownManager (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._addClientUnitListeners (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._assign (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._clearVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._createCooldownManager (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._createRequestProcessor (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._createVehicelsWatcher (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._doStartBattleRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._doStopBattleRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._getRequestHandlers (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._getRequestProcessor (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._getTimeLeftInIdle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._isInCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._reassign (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._removeClientUnitListeners (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._resetPlayerReadiness (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._setReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._setVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._switchActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._switchRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity._unassign (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.addListener (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.assign (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.changeComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.changeDivision (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.changeOpened (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.closeSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.doAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.doBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.doLeadershipNotificationShown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getCandidates (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getCensoredComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getCooldownTime (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getExtra (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getMembers (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getPlayers (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getReadyStates (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getRoster (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getRosterType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getShowLeadershipNotification (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getSlotState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getStats (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getUnit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.giveLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.initEvents (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.invite (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.isDynamic (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.isVehiclesReadyToBattle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.kick (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.lock (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.resetPlayerReadiness (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.restore (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.setPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.setReserve (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.setRostersSlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.setVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.setVehicleList (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.togglePlayerReadyAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitPlayersListChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitReadyMaskChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitSizeChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntity.validateLevels (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntity — INHERITS → gui.prb_control.entities.base.unit.entity._UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitEntryPoint.setAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitIntroEntity — INHERITS → gui.prb_control.entities.base.unit.entity._UnitIntroEntity (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitIntroEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitIntroPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitIntroPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitIntroPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitIntroPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitIntroPermissions — INHERITS → gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeClosedSlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeRosters (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeUnitState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canLead (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canSetReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canStartAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canStartBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canStopAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.canStopBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitPermissions.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitPermissions — INHERITS → gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitRequestProcessor._onResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitRequestProcessor._sendNextRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitRequestProcessor._sendRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.doRawRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.doRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.doRequestChain (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.unitMgr_onUnitErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitRequestProcessor.unitMgr_onUnitResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitRequestProcessor — INHERITS → gui.prb_control.entities.base.requester.IUnitRequestProcessor (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher._UnitVehiclesWatcher__onIgrRoomChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher._UnitVehiclesWatcher__onRentUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher._UnitVehiclesWatcher__onVehiclesUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher.validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.UnitVehiclesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.entity.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.base.unit.entity.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.entity.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.base.unit.entity.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.entity.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.base.unit.entity.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity._UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitEntity._buildFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitEntity._buildPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitEntity._buildStats (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitEntity.getRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitEntity.getSlotsIterator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitEntity.getUnitFullData (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitEntity.invalidateSelectedVehicles (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitEntity.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitEntity.isParentControlActivated (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitEntity.request (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitEntity — INHERITS → gui.prb_control.entities.base.unit.entity.BaseUnitEntity (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity._UnitEntity — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity._getUnit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity._loadUnit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity._showWindow (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity._unloadUnit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity.getUnit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntity — INHERITS → gui.prb_control.entities.base.unit.entity._UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.unit.entity — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.base.unit.entity — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.prb_control.entities.base.unit.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.base.unit.entity — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity — IMPORTS → account_helpers (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity — IMPORTS → cgi (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity — IMPORTS → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity — IMPORTS → gui.prb_control.items.unit_items (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.entity — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:48Z | runtime_introspection | Read-only REPL inventory: 460 symbols and 462 relationships.
