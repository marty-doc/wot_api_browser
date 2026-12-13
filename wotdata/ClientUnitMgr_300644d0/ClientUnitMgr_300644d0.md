# ClientUnitMgr runtime API

- Module: ClientUnitMgr
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:25Z
- Symbols: 140
- Resources: 0

## Runtime symbols

### ClientUnitMgr

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CMD_NAMES", 
    "ClientUnit", 
    "ClientUnitBrowser", 
    "ClientUnitMgr", 
    "Event", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "UNIT_BROWSER_CMD", 
    "UNIT_BROWSER_TYPE", 
    "UNIT_ERROR", 
    "UNIT_SLOT", 
    "UnitClientAPI", 
    "UnitRosterSlot", 
    "absolute_import", 
    "iteritems", 
    "listvalues", 
    "pickle"
  ]
}

### ClientUnitMgr.ClientUnit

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

### ClientUnitMgr.ClientUnit._addPlayer

- Kind: method
- Signature: (self, accountDBID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit._changePlayerRole

- Kind: method
- Signature: (self, accountDBID, roleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit._clearVehicle

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit._closeSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit._delProfileVehicle

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit._giveLeadership

- Kind: method
- Signature: (self, newLeaderDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit._openSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit._removePlayer

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit._setEstimatedTimeInQueue

- Kind: method
- Signature: (self, estimatedTimeInQueue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit._setProfileVehicle

- Kind: method
- Signature: (self, accountDBID, vehCompDescr, vehOutfitCD, seasonType, marksOnGun, prestigeLevel, stFrags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit._setReadyMask

- Kind: method
- Signature: (self, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit._setUnitFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit._setVehicle

- Kind: method
- Signature: (self, accountDBID, vehTypeCompDescr, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit._setVehicleList

- Kind: method
- Signature: (self, accountDBID, vehShortList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit._unpackPlayer

- Kind: method
- Signature: (self, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit._unpackVehicleDict

- Kind: method
- Signature: (self, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.arePlayersReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.clearAutoSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getCreator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getCreatorDBID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getEstimatedTimeInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getFreeSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getLegionarySlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getMemberVehicles

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getModalTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getPlayer

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getPlayerSlotIdx

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getPlayerSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getProfiles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getReadyMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getRoster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getRosterTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getSelectedVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.isEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.isOccupied

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.isPlayerReadyInSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.isPrebattlesSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.isRosterSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.isSlotClosed

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.isSlotDisabled

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.isSlotFree

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.isSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.lock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.removeAutoSearchFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.setAutoSearchFlags

- Kind: method
- Signature: (self, accountDBID, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.setComment

- Kind: method
- Signature: (self, strComment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.setModalTimestamp

- Kind: method
- Signature: (self, serverTimestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.unlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.unpackOps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnit.updateUnitExtras

- Kind: method
- Signature: (self, updateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

### ClientUnitMgr.ClientUnitBrowser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "clear", 
    "left", 
    "onError", 
    "onResultsSet", 
    "onResultsUpdate", 
    "recenter", 
    "refresh", 
    "right", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientUnitMgr.ClientUnitBrowser.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

### ClientUnitMgr.ClientUnitBrowser.left

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

### ClientUnitMgr.ClientUnitBrowser.onError

- Kind: method
- Signature: (self, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

### ClientUnitMgr.ClientUnitBrowser.onResultsSet

- Kind: method
- Signature: (self, pickledBrowserResultsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

### ClientUnitMgr.ClientUnitBrowser.onResultsUpdate

- Kind: method
- Signature: (self, pickledBrowserUpdatesDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

### ClientUnitMgr.ClientUnitBrowser.recenter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

### ClientUnitMgr.ClientUnitBrowser.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

### ClientUnitMgr.ClientUnitBrowser.right

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

### ClientUnitMgr.ClientUnitBrowser.subscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

### ClientUnitMgr.ClientUnitBrowser.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

### ClientUnitMgr.ClientUnitMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ClientUnitMgr__getNextRequestID", 
    "_callAPI", 
    "_clearUnit", 
    "_doUnitCmd", 
    "_restore", 
    "clear", 
    "doCustomUnitCmd", 
    "invite", 
    "join", 
    "onUnitCallOk", 
    "onUnitError", 
    "onUnitNotify", 
    "onUnitUpdate", 
    "setAllRosterSlots", 
    "unit"
  ], 
  "bases": [
    "AccountUnitAPI.UnitClientAPI"
  ]
}

### ClientUnitMgr.ClientUnitMgr._ClientUnitMgr__getNextRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

### ClientUnitMgr.ClientUnitMgr._callAPI

- Kind: method
- Signature: (self, methodName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

### ClientUnitMgr.ClientUnitMgr._clearUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

### ClientUnitMgr.ClientUnitMgr._doUnitCmd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

### ClientUnitMgr.ClientUnitMgr._restore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

### ClientUnitMgr.ClientUnitMgr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

### ClientUnitMgr.ClientUnitMgr.doCustomUnitCmd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

### ClientUnitMgr.ClientUnitMgr.invite

- Kind: method
- Signature: (self, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

### ClientUnitMgr.ClientUnitMgr.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

### ClientUnitMgr.ClientUnitMgr.onUnitCallOk

- Kind: method
- Signature: (self, requestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

### ClientUnitMgr.ClientUnitMgr.onUnitError

- Kind: method
- Signature: (self, requestID, unitMgrID, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

### ClientUnitMgr.ClientUnitMgr.onUnitNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

### ClientUnitMgr.ClientUnitMgr.onUnitUpdate

- Kind: method
- Signature: (self, unitMgrID, packedUnit, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

### ClientUnitMgr.ClientUnitMgr.setAllRosterSlots

- Kind: method
- Signature: (self, rosterDefsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

### ClientUnitMgr.ClientUnitMgr.unit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

### ClientUnitMgr.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientUnitMgr.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientUnitMgr.UNIT_BROWSER_CMD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LEFT", 
    "REFRESH", 
    "RIGHT"
  ], 
  "bases": []
}

### ClientUnitMgr.UNIT_BROWSER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "NOT_RATED_UNITS"
  ], 
  "bases": []
}

### ClientUnitMgr.UNIT_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 116, 
  "attribute_names": [
    "ACCOUNT_BANNED", 
    "ACCOUNT_RESTORED", 
    "ADD_MEMBER_FAIL", 
    "ADD_PLAYER_FAIL", 
    "ALREADY_INVITED", 
    "ALREADY_IN_SLOT", 
    "ALREADY_JOINED_UNIT", 
    "ASSIGN_MEMBER_FAIL", 
    "ASYNC_CALL_FAILED", 
    "BAD_ACCOUNT_TYPE", 
    "BAD_ARENA_BONUS_TYPE", 
    "BAD_CLAN", 
    "BAD_DIVISION", 
    "BAD_FALLOUT_TYPE", 
    "BAD_JOINING_ACC", 
    "BAD_PARAMS", 
    "BAD_POINTS_SUM", 
    "BAD_ROSTER_PACK", 
    "BAD_SLOT_IDX", 
    "BAD_VEHICLES_SET", 
    "BAD_VEHICLE_LEVEL", 
    "BAD_VEHICLE_TYPE", 
    "BAD_WGSH_CMD", 
    "CANNOT_LEAD", 
    "CANT_CHANGE_DIVISION", 
    "CANT_FIND_UNIT_MGR", 
    "CANT_INVITE", 
    "CANT_PICK_LEADER", 
    "CLAN_CHANGED", 
    "COMP7_QUALIFICATION", 
    "COOLDOWN", 
    "EXPIRED_PLAY_LIMITS", 
    "EXPIRED_PLAY_LIMITS_TO_COMMANDER", 
    "EXTERNAL_UNIT_NOT_ENABLED", 
    "FAIL_EXT_ACCOUNT_CALL", 
    "FAIL_EXT_BATTLE_MGR_CALL", 
    "FAIL_EXT_UNIT_MGR_CALL", 
    "FAIL_EXT_UNIT_QUEUE_CALL", 
    "FAIL_EXT_UNIT_QUEUE_START", 
    "FAIL_UNIT_METHOD", 
    "FORT_BATTLE_END", 
    "GET_READY_VEHICLE_FAIL", 
    "GET_VEHICLE_FAIL", 
    "HAS_IN_ARENA_MEMBERS", 
    "INSUFFICIENT_ROLE", 
    "INVALID_ACCOUNT", 
    "INVITE_REMOVED", 
    "JOIN_CTX_LOCK", 
    "KICKED_CANDIDATE", 
    "KICKED_PLAYER", 
    "KICKED_PLAYER_TO_JOIN_ASSEMBLED_UNIT", 
    "KICKED_SEARCH_ONLY_PLAYER", 
    "LEGIONARIES_FORBIDDEN", 
    "MODE_OFFLINE", 
    "NOT_IDLE", 
    "NOT_INVITED", 
    "NOT_IN_QUEUE", 
    "NOT_IN_SEARCH", 
    "NOT_READY", 
    "NO_ACCOUNT", 
    "NO_ARENA_VEHICLES", 
    "NO_AVAILABLE_SLOTS", 
    "NO_CLAN_MEMBERS", 
    "NO_PLAYER", 
    "NO_UNIT", 
    "NO_UNIT_ASSEMBLER", 
    "NO_UNIT_MGR", 
    "NO_VEHICLES", 
    "OFFLINE_PLAYER", 
    "OFF_SEASON", 
    "OK", 
    "PLAYER_IGNORED", 
    "PLAYER_READY", 
    "PREV_RATED_BATTLE_IN_PROGRESS", 
    "REMOVED_PLAYER", 
    "REMOVE_PLAYER_FAIL", 
    "RESTRICT_INVITED", 
    "RESTRICT_LEGIONARIES", 
    "SET_MEMBER_READY_FAIL", 
    "SLOT_NOT_CLOSED", 
    "SLOT_OCCUPIED", 
    "SLOT_RESERVED", 
    "SORTIES_FORBIDDEN", 
    "SPEC_BATTLE_END", 
    "TIMEOUT", 
    "TOO_FEW_POINTS", 
    "TOO_FEW_VEHICLES", 
    "TOO_FEW_VEHICLE_TYPE", 
    "TOO_MANY_CLOSED_SLOTS", 
    "TOO_MANY_LEGIONARIES", 
    "TOO_MANY_ROSTERS", 
    "TOO_MANY_VEHICLES", 
    "TOO_MANY_VEHICLE_TYPE", 
    "UNIT_ADD_FAIL", 
    "UNIT_ASSEMBLER_DISABLED", 
    "UNIT_ASSEMBLER_NO_DATE_RECEIVED", 
    "UNIT_ASSEMBLER_NO_MATCH_POSSIBLE", 
    "UNIT_ASSEMBLER_TIMEOUT", 
    "UNIT_ASSEMBLER_UNIT_NOT_SUPPORTED", 
    "UNIT_BACK_TO_QUEUE", 
    "UNIT_CHANGED_LEADER", 
    "UNIT_DESTROYED", 
    "UNIT_KICKED_FROM_QUEUE", 
    "UNIT_LOCKED_IN_QUEUE", 
    "UNIT_MGR_ENTITY_CREATION_FAIL", 
    "UNIT_NOT_IN_QUEUE", 
    "UNIT_RESTORED", 
    "VEHICLE_MISMATCH", 
    "VEHICLE_NOT_CHOSEN", 
    "WAITING_FOR_JOIN", 
    "WRONG_UNITMGR", 
    "WRONG_UNIT_API", 
    "WRONG_UNIT_REQUISITES", 
    "WRONG_VEHICLE"
  ], 
  "bases": []
}

### ClientUnitMgr.UNIT_SLOT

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

### ClientUnitMgr.UnitClientAPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_callAPI", 
    "_callUnitAPI", 
    "_doCreate", 
    "_doUnitCmd", 
    "assign", 
    "closeSlot", 
    "create", 
    "createBattleRoyaleSquad", 
    "createEpicSquad", 
    "createEventSquad", 
    "createFunRandomSquad", 
    "createMapboxSquad", 
    "createSquad", 
    "createSquadByPrbType", 
    "createSquadByQueueType", 
    "doUnitCmd", 
    "fit", 
    "getUnitMgrID", 
    "giveLeadership", 
    "invite", 
    "join", 
    "kick", 
    "leave", 
    "lockUnit", 
    "openUnit", 
    "reassign", 
    "setAllRosterSlots", 
    "setArenaType", 
    "setComment", 
    "setDevMode", 
    "setGameplaysMask", 
    "setMember", 
    "setReady", 
    "setRosterSlot", 
    "setVehicle", 
    "setVehicleList", 
    "setVehicleType", 
    "startAutoSearch", 
    "startBattle", 
    "stopAutoSearch", 
    "stopBattle", 
    "unassign", 
    "unfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientUnitMgr.UnitClientAPI._callAPI

- Kind: method
- Signature: (self, methodName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI._callUnitAPI

- Kind: method
- Signature: (self, methodName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI._doCreate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI._doUnitCmd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.assign

- Kind: method
- Signature: (self, playerID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.closeSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.createBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.createEpicSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.createEventSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.createFunRandomSquad

- Kind: method
- Signature: (self, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.createMapboxSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.createSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.createSquadByPrbType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.createSquadByQueueType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.doUnitCmd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.fit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.getUnitMgrID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.giveLeadership

- Kind: method
- Signature: (self, memberDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.invite

- Kind: method
- Signature: (self, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.kick

- Kind: method
- Signature: (self, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.lockUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.openUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.reassign

- Kind: method
- Signature: (self, playerID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.setAllRosterSlots

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.setArenaType

- Kind: method
- Signature: (self, arenaTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.setComment

- Kind: method
- Signature: (self, strComment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.setDevMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.setGameplaysMask

- Kind: method
- Signature: (self, gameplaysMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.setMember

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.setReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.setRosterSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.setVehicleList

- Kind: method
- Signature: (self, vehicleList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.setVehicleType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.startAutoSearch

- Kind: method
- Signature: (self, userFilterFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.startBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.stopAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.stopBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.unassign

- Kind: method
- Signature: (self, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitClientAPI.unfit

- Kind: method
- Signature: (self, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

### ClientUnitMgr.UnitRosterSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

### ClientUnitMgr.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientUnitMgr.listvalues

- Kind: function
- Signature: (d)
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

- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.clear (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.left (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.onError (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.onResultsSet (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.onResultsUpdate (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.recenter (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.refresh (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.right (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.subscribe (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.unsubscribe (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr._ClientUnitMgr__getNextRequestID (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr._callAPI (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr._clearUnit (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr._doUnitCmd (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr._restore (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.clear (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.doCustomUnitCmd (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.invite (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.join (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.onUnitCallOk (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.onUnitError (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.onUnitNotify (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.onUnitUpdate (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.setAllRosterSlots (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_PROPERTY → ClientUnitMgr.ClientUnitMgr.unit (Runtime property descriptor)
- ClientUnitMgr.ClientUnitMgr — INHERITS → AccountUnitAPI.UnitClientAPI (Runtime class __bases__)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._addPlayer (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._changePlayerRole (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._clearVehicle (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._closeSlot (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._delProfileVehicle (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._giveLeadership (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._openSlot (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._removePlayer (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._setEstimatedTimeInQueue (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._setProfileVehicle (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._setReadyMask (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._setUnitFlags (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._setVehicle (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._setVehicleList (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._unpackPlayer (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._unpackVehicleDict (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.arePlayersReady (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.clearAutoSearchFlags (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.destroy (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getComment (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getCreator (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getCreatorDBID (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getEstimatedTimeInQueue (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getExtra (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getFlags (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getFreeSlots (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getLegionarySlots (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getMemberVehicles (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getMembers (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getModalTimestamp (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getPlayer (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getPlayerSlotIdx (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getPlayerSlots (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getPlayers (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getPrebattleType (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getProfiles (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getReadyMask (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getRoster (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getRosterTypeID (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getSelectedVehicleLevels (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getVehicles (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isEvent (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isOccupied (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isPlayerReadyInSlot (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isPrebattlesSquad (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isRosterSet (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isSlotClosed (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isSlotDisabled (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isSlotFree (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isSquad (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.lock (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.removeAutoSearchFlags (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.setAutoSearchFlags (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.setComment (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.setModalTimestamp (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.unlock (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.unpackOps (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.updateUnitExtras (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — INHERITS → UnitBase.UnitBase (Runtime class __bases__)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI._callAPI (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI._callUnitAPI (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI._doCreate (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI._doUnitCmd (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.assign (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.closeSlot (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.create (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.createBattleRoyaleSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.createEpicSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.createEventSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.createFunRandomSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.createMapboxSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.createSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.createSquadByPrbType (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.createSquadByQueueType (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.doUnitCmd (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.fit (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.getUnitMgrID (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.giveLeadership (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.invite (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.join (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.kick (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.leave (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.lockUnit (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.openUnit (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.reassign (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setAllRosterSlots (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setArenaType (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setComment (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setDevMode (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setGameplaysMask (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setMember (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setReady (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setRosterSlot (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setVehicle (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setVehicleList (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setVehicleType (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.startAutoSearch (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.startBattle (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.stopAutoSearch (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.stopBattle (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.unassign (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.unfit (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientUnitMgr.UnitRosterSlot — INHERITS → UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- ClientUnitMgr — IMPORTS → Event (Runtime module namespace reference)
- ClientUnitMgr — IMPORTS → future.moves.pickle (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:35Z | runtime_introspection | Read-only REPL inventory: 140 symbols and 133 relationships.
