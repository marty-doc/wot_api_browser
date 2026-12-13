# gui.prb_control.entities.base.squad.entity runtime API

- Module: gui.prb_control.entities.base.squad.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:47Z
- Symbols: 483
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.squad.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "IAppLoader", 
    "LOG_ERROR", 
    "R", 
    "REQ_CRITERIA", 
    "SelectResult", 
    "SquadActionsHandler", 
    "SquadActionsValidator", 
    "SquadEntity", 
    "SquadEntryPoint", 
    "SquadPermissions", 
    "SquadSettingsCtx", 
    "UnitEntity", 
    "UnitEntryPoint", 
    "VIEW_ALIAS", 
    "Vehicle", 
    "ViewKey", 
    "absolute_import", 
    "dependency", 
    "g_eventDispatcher", 
    "g_prbCtrlEvents", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.prb_control.entities.base.squad.entity.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.IAppLoader"
}

### gui.prb_control.entities.base.squad.entity.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.squad.entity.REQ_CRITERIA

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

### gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.REQ_CRITERIA"
}

### gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.REQ_CRITERIA"
}

### gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.REQ_CRITERIA"
}

### gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.REQ_CRITERIA"
}

### gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.REQ_CRITERIA"
}

### gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.REQ_CRITERIA"
}

### gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.REQ_CRITERIA"
}

### gui.prb_control.entities.base.squad.entity.SelectResult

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

### gui.prb_control.entities.base.squad.entity.SelectResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SelectResult"
}

### gui.prb_control.entities.base.squad.entity.SelectResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SelectResult"
}

### gui.prb_control.entities.base.squad.entity.SelectResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SelectResult"
}

### gui.prb_control.entities.base.squad.entity.SelectResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.SelectResult"
}

### gui.prb_control.entities.base.squad.entity.SelectResult.newEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.SelectResult"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_checkVehicleAmmo", 
    "_getTeamReady", 
    "_goToQueueUI", 
    "_isSquadHavePlayersInBattle", 
    "_loadWindow", 
    "_onKickedFromQueue", 
    "_setCreatorReady", 
    "_showInviteSentMessage", 
    "_updateSquadCtx", 
    "_validateUnitState", 
    "clear", 
    "execute", 
    "executeFini", 
    "executeInit", 
    "exitFromQueue", 
    "processInvites", 
    "setPlayerInfoChanged", 
    "setPlayersChanged", 
    "setUnitChanged", 
    "usersStorage"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
  ]
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._checkVehicleAmmo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._getTeamReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._isSquadHavePlayersInBattle

- Kind: method
- Signature: (slotPlayer, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._loadWindow

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._onKickedFromQueue

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._setCreatorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._showInviteSentMessage

- Kind: method
- Signature: (self, accountsToInvite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._updateSquadCtx

- Kind: method
- Signature: (self, initCtx, squadCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler._validateUnitState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.execute

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.executeFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.executeInit

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.processInvites

- Kind: method
- Signature: (self, accountsToInvite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.setPlayerInfoChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.setPlayersChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsHandler.setUnitChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsHandler"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

### gui.prb_control.entities.base.squad.entity.SquadActionsValidator._createLevelsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsValidator"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsValidator"
}

### gui.prb_control.entities.base.squad.entity.SquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadActionsValidator"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_SquadEntity__appLoader", 
    "_SquadEntity__clearCustomVehicleStates", 
    "_SquadEntity__resourceSplitter", 
    "_SquadEntity__showDefaultDialog", 
    "_buildPermissions", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_showUnitActionNames", 
    "_updateVehicleState", 
    "_vehicleStateCondition", 
    "canKeepMode", 
    "doSelectAction", 
    "fini", 
    "getSquadLevelBounds", 
    "hasLockedState", 
    "init", 
    "invalidateVehicleStates", 
    "isBalancedSquadEnabled", 
    "loadHangar", 
    "rejoin", 
    "setVehicle", 
    "showDialog", 
    "unit_onUnitRosterChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

### gui.prb_control.entities.base.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Kind: method
- Signature: (self, resourceStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity._buildPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity._updateVehicleState

- Kind: method
- Signature: (self, vehicle, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity._vehicleStateCondition

- Kind: method
- Signature: (self, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity.getSquadLevelBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity.invalidateVehicleStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity.loadHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity.setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity.showDialog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntity"
}

### gui.prb_control.entities.base.squad.entity.SquadEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "join", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

### gui.prb_control.entities.base.squad.entity.SquadEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
}

### gui.prb_control.entities.base.squad.entity.SquadEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
}

### gui.prb_control.entities.base.squad.entity.SquadPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeLeadership", 
    "canExitFromQueue", 
    "canStealLeadership"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
  ]
}

### gui.prb_control.entities.base.squad.entity.SquadPermissions.canChangeLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadPermissions"
}

### gui.prb_control.entities.base.squad.entity.SquadPermissions.canExitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadPermissions"
}

### gui.prb_control.entities.base.squad.entity.SquadPermissions.canStealLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadPermissions"
}

### gui.prb_control.entities.base.squad.entity.SquadSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SquadSettingsCtx__accountsToInvite", 
    "getAccountsToInvite", 
    "getID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.base.squad.entity.SquadSettingsCtx.getAccountsToInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadSettingsCtx"
}

### gui.prb_control.entities.base.squad.entity.SquadSettingsCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadSettingsCtx"
}

### gui.prb_control.entities.base.squad.entity.SquadSettingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.SquadSettingsCtx"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity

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

### gui.prb_control.entities.base.squad.entity.UnitEntity._addClientUnitListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._buildPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._clearVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._createCooldownManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._createRequestProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._createRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._createVehicelsWatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._doStartBattleRequest

- Kind: method
- Signature: (self, ctx, flags, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._doStopBattleRequest

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._getRequestHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._getRequestProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._getTimeLeftInIdle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._isInCoolDown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._reassign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._removeClientUnitListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._resetPlayerReadiness

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._setReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._switchActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._switchRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity._unassign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.changeComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.changeDivision

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.changeOpened

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.closeSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.doAutoSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.doBattleQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.doLeadershipNotificationShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getCandidates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getCensoredComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getCooldownTime

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getExtra

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getFlags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getMembers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getPlayerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getPlayers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getReadyStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getRoster

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getRosterType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getShowLeadershipNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getSlotState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.getVehiclesInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.giveLeadership

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.initEvents

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.invite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.isDynamic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.isPlayerJoined

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.isVehiclesReadyToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.kick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.lock

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.resetPlayerReadiness

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.restore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.setPlayerReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.setReserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.setRostersSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.setVehicleList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.togglePlayerReadyAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitExtraChanged

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitFlagsChanged

- Kind: method
- Signature: (self, prevFlags, nextFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerAdded

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerProfileVehicleChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerRemoved

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerVehDictChanged

- Kind: method
- Signature: (self, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitReadyMaskChanged

- Kind: method
- Signature: (self, prevMask, nextMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitSearchFlagsChanged

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitSettingChanged

- Kind: method
- Signature: (self, opCode, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitVehicleChanged

- Kind: method
- Signature: (self, dbID, vehInvID, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntity.validateLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntity"
}

### gui.prb_control.entities.base.squad.entity.UnitEntryPoint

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

### gui.prb_control.entities.base.squad.entity.UnitEntryPoint._doCreate

- Kind: method
- Signature: (self, unitMgr, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntryPoint"
}

### gui.prb_control.entities.base.squad.entity.UnitEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntryPoint"
}

### gui.prb_control.entities.base.squad.entity.UnitEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntryPoint"
}

### gui.prb_control.entities.base.squad.entity.UnitEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntryPoint"
}

### gui.prb_control.entities.base.squad.entity.UnitEntryPoint.setAccountsToInvite

- Kind: method
- Signature: (self, accountsToInvite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.UnitEntryPoint"
}

### gui.prb_control.entities.base.squad.entity.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.prb_control.entities.base.squad.entity.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 350, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.entity.Vehicle"
}

### gui.prb_control.entities.base.squad.entity.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.prb_control.entities.base.squad.entity.g_eventDispatcher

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

### gui.prb_control.entities.base.squad.entity.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.squad.entity.wg_await

- Kind: function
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

- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.attachCursor (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.changeSpace (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.createBattle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.createLobby (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.detachCursor (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.fini (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.getApp (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.handleKey (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.init (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.showLobby (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.IAppLoader.syncCursor (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SelectResult — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.SelectResult — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.SelectResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler._checkVehicleAmmo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler._getTeamReady (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler._loadWindow (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler._onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler._setCreatorReady (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler._showInviteSentMessage (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler._updateSquadCtx (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler._validateUnitState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler.clear (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler.executeFini (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler.processInvites (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler.setPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler.setPlayersChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsHandler.setUnitChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsHandler — INHERITS → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.SquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadActionsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntity — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.SquadEntity — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.SquadEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.SquadPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadPermissions.canExitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadPermissions — INHERITS → gui.prb_control.entities.base.unit.permissions.UnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.SquadSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadSettingsCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.SquadSettingsCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._addClientUnitListeners (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._assign (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._clearVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._createCooldownManager (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._createRequestProcessor (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._createVehicelsWatcher (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._doStartBattleRequest (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._doStopBattleRequest (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._getRequestHandlers (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._getRequestProcessor (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._getTimeLeftInIdle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._isInCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._reassign (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._removeClientUnitListeners (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._resetPlayerReadiness (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._setReady (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._setVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._switchActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._switchRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity._unassign (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.addListener (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.assign (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.changeComment (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.changeDivision (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.changeOpened (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.closeSlot (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.doAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.doBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.doLeadershipNotificationShown (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getCandidates (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getCensoredComment (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getComment (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getCooldownTime (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getExtra (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getFlags (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getMembers (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getPlayers (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getReadyStates (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getRoster (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getRosterType (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getShowLeadershipNotification (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getSlotState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getStats (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getUnit (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.giveLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.initEvents (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.invite (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.isDynamic (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.isVehiclesReadyToBattle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.kick (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.lock (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.resetPlayerReadiness (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.restore (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.setPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.setReserve (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.setRostersSlots (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.setVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.setVehicleList (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.togglePlayerReadyAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitPlayersListChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitReadyMaskChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitSizeChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntity.validateLevels (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntity — INHERITS → gui.prb_control.entities.base.unit.entity._UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.UnitEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.UnitEntryPoint.setAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.UnitEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._buildCrew (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._compare (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._getDescriptor (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._getShortInfo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._mayPurchase (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle._sortByType (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.clearCustomState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.copyCrew (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getAnchors (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getCustomState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getMechanics (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getRentPackage (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getShopIcon (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.hasLockMode (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.hasOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.hasStyle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.initCrew (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.installPostProgression (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.isGroupReady (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.mayPurchase (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.mayRent (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.mayRestore (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.setCustomState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.squad.entity.Vehicle.setOutfits (Runtime class dictionary)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.battleAbilities (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.battleBoosters (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.bonuses (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.buyPrices (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.canSell (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.canTradeIn (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.canTradeOff (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.chassis (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.clanLock (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.compactDescr (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.consumables (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.crew (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.crewIndices (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.discountPercentage (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.engine (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.fuelTank (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.fullDescription (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.groupIDs (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.gun (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.hasConsumables (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.hasCrew (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.hasShells (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.hasTurrets (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.health (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.icon (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.iconContour (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.iconSmall (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.iconUnique (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.invID (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isAlive (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isBroken (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isCollectible (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isCrewFull (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isDisabled (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isElite (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isEvent (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isExternalRent (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isFavorite (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isFullyElite (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isInBattle (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isInUnit (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isLocked (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isModeHidden (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isObserver (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isPremium (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isPurchased (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isRentable (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isRented (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isScout (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isSecret (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isSelected (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isSpecial (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isTelecom (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isUnique (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isWotPlus (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.isXPToTman (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.lastCrew (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.level (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.lock (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.longUserName (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.minRentDuration (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.minRentPrice (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.miscAttrs (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.modelState (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.modules (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.name (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.optDevices (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.outfits (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.postProgression (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.radio (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.rentCompensation (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.rentPackages (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.repairCost (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.restorePrice (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.role (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.roleActions (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.roleLabel (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.searchableUserName (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.settings (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.setupLayouts (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.shells (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.shortUserName (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.tags (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.turret (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.type (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.typeDescr (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.typeUserName (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.unlockedBy (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.userName (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.entity.Vehicle.xp (Runtime property descriptor)
- gui.prb_control.entities.base.squad.entity.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.prb_control.entities.base.squad.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.base.squad.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.base.squad.entity — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:47Z | runtime_introspection | Read-only REPL inventory: 483 symbols and 481 relationships.
