# ClientUnit runtime API

- Module: ClientUnit
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:35Z
- Symbols: 177
- Resources: 0

## Runtime symbols

### ClientUnit

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "ClientUnit", 
    "Event", 
    "LEADER_SLOT", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "PLAYER_ID_CHR", 
    "PREBATTLE_TYPE", 
    "TYPE_CHECKING", 
    "UNDEFINED_ESTIMATED_TIME", 
    "UNIT_OP", 
    "UNIT_ROLE", 
    "UnitBase", 
    "VEH_LEN_CHR", 
    "VEH_LEN_SIZE", 
    "_EXTRA_BY_PRB_TYPE", 
    "_ExternalPrebattleExtra", 
    "_FunRandomSquadExtra", 
    "absolute_import", 
    "makeTupleByDict", 
    "namedtuple", 
    "struct", 
    "viewitems", 
    "viewvalues"
  ]
}

### ClientUnit.ClientUnit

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

### ClientUnit.ClientUnit._addPlayer

- Kind: method
- Signature: (self, accountDBID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit._changePlayerRole

- Kind: method
- Signature: (self, accountDBID, roleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit._clearVehicle

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit._closeSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit._delProfileVehicle

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit._giveLeadership

- Kind: method
- Signature: (self, newLeaderDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit._openSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit._removePlayer

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit._setEstimatedTimeInQueue

- Kind: method
- Signature: (self, estimatedTimeInQueue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit._setProfileVehicle

- Kind: method
- Signature: (self, accountDBID, vehCompDescr, vehOutfitCD, seasonType, marksOnGun, prestigeLevel, stFrags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit._setReadyMask

- Kind: method
- Signature: (self, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit._setUnitFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit._setVehicle

- Kind: method
- Signature: (self, accountDBID, vehTypeCompDescr, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit._setVehicleList

- Kind: method
- Signature: (self, accountDBID, vehShortList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit._unpackPlayer

- Kind: method
- Signature: (self, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit._unpackVehicleDict

- Kind: method
- Signature: (self, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.arePlayersReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.clearAutoSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getCreator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getCreatorDBID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getEstimatedTimeInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getFreeSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getLegionarySlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getMemberVehicles

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getModalTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getPlayer

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getPlayerSlotIdx

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getPlayerSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getProfiles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getReadyMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getRoster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getRosterTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getSelectedVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.isEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.isOccupied

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.isPlayerReadyInSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.isPrebattlesSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.isRosterSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.isSlotClosed

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.isSlotDisabled

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.isSlotFree

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.isSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.lock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.removeAutoSearchFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.setAutoSearchFlags

- Kind: method
- Signature: (self, accountDBID, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.setComment

- Kind: method
- Signature: (self, strComment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.setModalTimestamp

- Kind: method
- Signature: (self, serverTimestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.unlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.unpackOps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.ClientUnit.updateUnitExtras

- Kind: method
- Signature: (self, updateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.ClientUnit"
}

### ClientUnit.LEADER_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### ClientUnit.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientUnit.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientUnit.PLAYER_ID_CHR

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### ClientUnit.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### ClientUnit.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### ClientUnit.UNDEFINED_ESTIMATED_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### ClientUnit.UNIT_OP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ADD_PLAYER", 
    "ARENA_TYPE", 
    "CHANGE_ROLE", 
    "CLEAR_SEARCH_FLAGS", 
    "CLEAR_VEHICLE", 
    "CLOSE_SLOT", 
    "DEL_MEMBER", 
    "DEL_PLAYER_PROFILE", 
    "ESTIMATED_TIME_IN_QUEUE", 
    "EXTRAS_RESET", 
    "EXTRAS_UPDATE", 
    "GAMEPLAYS_MASK", 
    "GIVE_LEADERSHIP", 
    "MODAL_TIMESTAMP", 
    "OPEN_SLOT", 
    "READY_MASK", 
    "REMOVE_PLAYER", 
    "REMOVE_SEARCH_FLAGS", 
    "SET_COMMENT", 
    "SET_MEMBER", 
    "SET_PLAYER_PROFILE", 
    "SET_SEARCH_FLAGS", 
    "SET_SLOT", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "SQUAD_SIZE", 
    "UNIT_FLAGS", 
    "VEHICLE_DICT"
  ], 
  "bases": []
}

### ClientUnit.UNIT_ROLE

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

### ClientUnit.UnitBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 117, 
  "attribute_names": [
    "MAX_PLAYERS", 
    "_HEADER", 
    "_HEADER_SIZE", 
    "_IDS", 
    "_IDS_SIZE", 
    "_PLAYER_DATA", 
    "_PLAYER_DATA_SIZE", 
    "_PLAYER_SEARCH_FLAGS_TUPLE", 
    "_PLAYER_SEARCH_FLAGS_TUPLE_SIZE", 
    "_PLAYER_VEHICLES_LIST", 
    "_PLAYER_VEHICLES_LIST_SIZE", 
    "_PLAYER_VEHICLE_TUPLE", 
    "_PLAYER_VEHICLE_TUPLE_SIZE", 
    "_SLOT_PLAYERS", 
    "_SLOT_PLAYERS_SIZE", 
    "_UnitBase__packPlayerData", 
    "_UnitBase__packPlayerExtraData", 
    "_UnitBase__packProfileVehicle", 
    "_UnitBase__unpackPlayerData", 
    "_UnitBase__unpackPlayerExtraData", 
    "_UnitBase__unpackProfileVehicle", 
    "_UnitBase__updateReadyMask", 
    "_VEHICLE_DICT_HEADER", 
    "_VEHICLE_DICT_HEADER_SIZE", 
    "_VEHICLE_DICT_ITEM", 
    "_VEHICLE_DICT_ITEM_SIZE", 
    "_VEHICLE_PROFILE_HEADER", 
    "_VEHICLE_PROFILE_HEADER_SIZE", 
    "_addPlayer", 
    "_appendCmdrOp", 
    "_autoSelectProfileVehicle", 
    "_canUseVehicles", 
    "_changePlayerRole", 
    "_checkAllVehiclesMatchSlot", 
    "_clearVehicle", 
    "_closeSlot", 
    "_delMemberBySlot", 
    "_delProfileVehicle", 
    "_extrasHandler", 
    "_getLeaderDBID", 
    "_giveLeadership", 
    "_initClean", 
    "_initExtrasHandler", 
    "_isValidMember", 
    "_makePlayerExtraDataForClient", 
    "_openSlot", 
    "_opsFormatDefs", 
    "_packFullVehDictUpdates", 
    "_packVehicleDict", 
    "_refreshFreeSlots", 
    "_removePlayer", 
    "_reserveUnitSlot", 
    "_setArenaType", 
    "_setEstimatedTimeInQueue", 
    "_setGameplaysMask", 
    "_setMember", 
    "_setModalTimestamp", 
    "_setProfileVehicle", 
    "_setProfileVehicleByData", 
    "_setReadyMask", 
    "_setRosterSlot", 
    "_setSquadSize", 
    "_setUnitFlags", 
    "_setVehicle", 
    "_setVehicleList", 
    "_storeNotification", 
    "_unpackPlayer", 
    "_unpackRosterSlot", 
    "_unpackVehicleDict", 
    "anyReady", 
    "checkVehicleLevelsRange", 
    "checkVehicleTypesRange", 
    "clearAutoSearchFlags", 
    "dump", 
    "getAccountsStates", 
    "getAutoSearchFlags", 
    "getAutoSearchFlagsOfAccount", 
    "getClosedSlotsCount", 
    "getCommanderDBID", 
    "getLegionaryCount", 
    "getLegionaryMaxCount", 
    "getMaxSlotCount", 
    "getPacked", 
    "getPointsSum", 
    "getRosterType", 
    "getSquadSize", 
    "hasAutoSearchFlags", 
    "hasInArenaMembers", 
    "isDevMode", 
    "isDirty", 
    "isDynamic", 
    "isEmpty", 
    "isFinishAssembling", 
    "isIdle", 
    "isInArena", 
    "isInQueue", 
    "isInSearch", 
    "isInviteOnly", 
    "isLocked", 
    "isMemberReady", 
    "isMultiVehicle", 
    "isReady", 
    "isSortiesForbidden", 
    "isSquad", 
    "pack", 
    "removeAutoSearchFlags", 
    "resetExtras", 
    "setAutoSearchFlags", 
    "setComment", 
    "setMemberReady", 
    "shouldPublish", 
    "unpack", 
    "updateUnitExtras"
  ], 
  "bases": [
    "ops_pack.OpsUnpacker"
  ]
}

### ClientUnit.UnitBase._UnitBase__packPlayerData

- Kind: method
- Signature: (self, accountDBID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._UnitBase__packPlayerExtraData

- Kind: method
- Signature: (packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._UnitBase__packProfileVehicle

- Kind: method
- Signature: (self, accountDBID, profileVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._UnitBase__unpackPlayerData

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._UnitBase__unpackPlayerExtraData

- Kind: method
- Signature: (packedData, initialOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._UnitBase__unpackProfileVehicle

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._UnitBase__updateReadyMask

- Kind: method
- Signature: (self, accountDBID, newSlotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._addPlayer

- Kind: method
- Signature: (self, accountDBID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._appendCmdrOp

- Kind: method
- Signature: (self, op, packedArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._autoSelectProfileVehicle

- Kind: method
- Signature: (self, accountDBID, unitVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._canUseVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._changePlayerRole

- Kind: method
- Signature: (self, accountDBID, roleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._checkAllVehiclesMatchSlot

- Kind: method
- Signature: (self, accountDBID, unitSlotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._clearVehicle

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._closeSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._delMemberBySlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._delProfileVehicle

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._extrasHandler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._getLeaderDBID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._giveLeadership

- Kind: method
- Signature: (self, newLeaderDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._initClean

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._initExtrasHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._isValidMember

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._makePlayerExtraDataForClient

- Kind: method
- Signature: (self, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._openSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._packFullVehDictUpdates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._packVehicleDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._refreshFreeSlots

- Kind: method
- Signature: (self, prevMax, newMax)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._removePlayer

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._reserveUnitSlot

- Kind: method
- Signature: (self, unitSlotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._setArenaType

- Kind: method
- Signature: (self, newArenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._setEstimatedTimeInQueue

- Kind: method
- Signature: (self, estimatedTimeInQueue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._setGameplaysMask

- Kind: method
- Signature: (self, newGameplaysMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._setMember

- Kind: method
- Signature: (self, accountDBID, slotChosenIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._setModalTimestamp

- Kind: method
- Signature: (self, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._setProfileVehicle

- Kind: method
- Signature: (self, accountDBID, vehCompDescr, vehOutfitCD, seasonType, marksOnGun, prestigeLevel, stFrags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._setProfileVehicleByData

- Kind: method
- Signature: (self, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._setReadyMask

- Kind: method
- Signature: (self, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._setRosterSlot

- Kind: method
- Signature: (self, rosterSlotIdx, packedSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._setSquadSize

- Kind: method
- Signature: (self, newSquadSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._setUnitFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._setVehicle

- Kind: method
- Signature: (self, accountDBID, vehTypeCompDescr, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._setVehicleList

- Kind: method
- Signature: (self, accountDBID, vehShortList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._storeNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._unpackPlayer

- Kind: method
- Signature: (self, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._unpackRosterSlot

- Kind: method
- Signature: (self, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase._unpackVehicleDict

- Kind: method
- Signature: (self, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.anyReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.checkVehicleLevelsRange

- Kind: method
- Signature: (self, lvlsByClass, commonLvls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.checkVehicleTypesRange

- Kind: method
- Signature: (self, vehicleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.clearAutoSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.dump

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.getAccountsStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.getAutoSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.getAutoSearchFlagsOfAccount

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.getClosedSlotsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.getCommanderDBID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.getLegionaryCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.getLegionaryMaxCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.getPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.getPointsSum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.getRosterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.getSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.hasAutoSearchFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.hasInArenaMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.isDevMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.isDirty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.isDynamic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.isFinishAssembling

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.isIdle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.isInArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.isInviteOnly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.isMemberReady

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.isMultiVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.isSortiesForbidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.isSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.removeAutoSearchFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.resetExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.setAutoSearchFlags

- Kind: method
- Signature: (self, accountDBID, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.setComment

- Kind: method
- Signature: (self, strComment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.setMemberReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.shouldPublish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.unpack

- Kind: method
- Signature: (self, packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.UnitBase.updateUnitExtras

- Kind: method
- Signature: (self, updateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit.UnitBase"
}

### ClientUnit.VEH_LEN_CHR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ClientUnit.VEH_LEN_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### ClientUnit._ExternalPrebattleExtra

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ExternalPrebattleExtra(rev,)

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "rev"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### ClientUnit._ExternalPrebattleExtra._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit._ExternalPrebattleExtra"
}

### ClientUnit._ExternalPrebattleExtra._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExternalPrebattleExtra object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "ClientUnit._ExternalPrebattleExtra"
}

### ClientUnit._ExternalPrebattleExtra._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExternalPrebattleExtra object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "ClientUnit._ExternalPrebattleExtra"
}

### ClientUnit._ExternalPrebattleExtra.rev

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientUnit._ExternalPrebattleExtra"
}

### ClientUnit._FunRandomSquadExtra

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

FunRandomSquadExtra(funEventID,)

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "funEventID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### ClientUnit._FunRandomSquadExtra._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnit._FunRandomSquadExtra"
}

### ClientUnit._FunRandomSquadExtra._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FunRandomSquadExtra object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "ClientUnit._FunRandomSquadExtra"
}

### ClientUnit._FunRandomSquadExtra._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FunRandomSquadExtra object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "ClientUnit._FunRandomSquadExtra"
}

### ClientUnit._FunRandomSquadExtra.funEventID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientUnit._FunRandomSquadExtra"
}

### ClientUnit.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientUnit.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientUnit.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientUnit.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit._addPlayer (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit._changePlayerRole (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit._clearVehicle (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit._closeSlot (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit._delProfileVehicle (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit._giveLeadership (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit._openSlot (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit._removePlayer (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit._setEstimatedTimeInQueue (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit._setProfileVehicle (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit._setReadyMask (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit._setUnitFlags (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit._setVehicle (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit._setVehicleList (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit._unpackPlayer (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit._unpackVehicleDict (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.arePlayersReady (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.clearAutoSearchFlags (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.destroy (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getComment (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getCreator (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getCreatorDBID (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getEstimatedTimeInQueue (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getExtra (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getFlags (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getFreeSlots (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getLegionarySlots (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getMemberVehicles (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getMembers (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getModalTimestamp (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getPlayer (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getPlayerSlotIdx (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getPlayerSlots (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getPlayers (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getPrebattleType (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getProfiles (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getReadyMask (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getRoster (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getRosterTypeID (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getSelectedVehicleLevels (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.getVehicles (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.isEvent (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.isOccupied (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.isPlayerReadyInSlot (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.isPrebattlesSquad (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.isRosterSet (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.isSlotClosed (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.isSlotDisabled (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.isSlotFree (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.isSquad (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.lock (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.removeAutoSearchFlags (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.setAutoSearchFlags (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.setComment (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.setModalTimestamp (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.unlock (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.unpackOps (Runtime class dictionary)
- ClientUnit.ClientUnit — DECLARES_METHOD → ClientUnit.ClientUnit.updateUnitExtras (Runtime class dictionary)
- ClientUnit.ClientUnit — INHERITS → UnitBase.UnitBase (Runtime class __bases__)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._UnitBase__packPlayerData (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._UnitBase__packPlayerExtraData (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._UnitBase__packProfileVehicle (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._UnitBase__unpackPlayerData (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._UnitBase__unpackPlayerExtraData (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._UnitBase__unpackProfileVehicle (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._UnitBase__updateReadyMask (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._addPlayer (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._appendCmdrOp (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._autoSelectProfileVehicle (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._canUseVehicles (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._changePlayerRole (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._checkAllVehiclesMatchSlot (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._clearVehicle (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._closeSlot (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._delMemberBySlot (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._delProfileVehicle (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._getLeaderDBID (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._giveLeadership (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._initClean (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._initExtrasHandler (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._isValidMember (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._makePlayerExtraDataForClient (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._openSlot (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._packFullVehDictUpdates (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._packVehicleDict (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._refreshFreeSlots (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._removePlayer (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._reserveUnitSlot (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._setArenaType (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._setEstimatedTimeInQueue (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._setGameplaysMask (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._setMember (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._setModalTimestamp (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._setProfileVehicle (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._setProfileVehicleByData (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._setReadyMask (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._setRosterSlot (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._setSquadSize (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._setUnitFlags (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._setVehicle (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._setVehicleList (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._storeNotification (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._unpackPlayer (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._unpackRosterSlot (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase._unpackVehicleDict (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.anyReady (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.checkVehicleLevelsRange (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.checkVehicleTypesRange (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.clearAutoSearchFlags (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.dump (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.getAccountsStates (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.getAutoSearchFlags (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.getAutoSearchFlagsOfAccount (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.getClosedSlotsCount (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.getCommanderDBID (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.getLegionaryCount (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.getLegionaryMaxCount (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.getMaxSlotCount (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.getPacked (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.getPointsSum (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.getRosterType (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.getSquadSize (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.hasAutoSearchFlags (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.hasInArenaMembers (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.isDevMode (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.isDirty (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.isDynamic (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.isEmpty (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.isFinishAssembling (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.isIdle (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.isInArena (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.isInQueue (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.isInSearch (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.isInviteOnly (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.isLocked (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.isMemberReady (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.isMultiVehicle (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.isReady (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.isSortiesForbidden (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.isSquad (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.pack (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.removeAutoSearchFlags (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.resetExtras (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.setAutoSearchFlags (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.setComment (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.setMemberReady (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.shouldPublish (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.unpack (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_METHOD → ClientUnit.UnitBase.updateUnitExtras (Runtime class dictionary)
- ClientUnit.UnitBase — DECLARES_PROPERTY → ClientUnit.UnitBase._extrasHandler (Runtime property descriptor)
- ClientUnit.UnitBase — INHERITS → ops_pack.OpsUnpacker (Runtime class __bases__)
- ClientUnit._ExternalPrebattleExtra — DECLARES_METHOD → ClientUnit._ExternalPrebattleExtra._asdict (Runtime class dictionary)
- ClientUnit._ExternalPrebattleExtra — DECLARES_METHOD → ClientUnit._ExternalPrebattleExtra._make (Runtime class dictionary)
- ClientUnit._ExternalPrebattleExtra — DECLARES_METHOD → ClientUnit._ExternalPrebattleExtra._replace (Runtime class dictionary)
- ClientUnit._ExternalPrebattleExtra — DECLARES_PROPERTY → ClientUnit._ExternalPrebattleExtra.rev (Runtime property descriptor)
- ClientUnit._ExternalPrebattleExtra — INHERITS → __builtin__.tuple (Runtime class __bases__)
- ClientUnit._FunRandomSquadExtra — DECLARES_METHOD → ClientUnit._FunRandomSquadExtra._asdict (Runtime class dictionary)
- ClientUnit._FunRandomSquadExtra — DECLARES_METHOD → ClientUnit._FunRandomSquadExtra._make (Runtime class dictionary)
- ClientUnit._FunRandomSquadExtra — DECLARES_METHOD → ClientUnit._FunRandomSquadExtra._replace (Runtime class dictionary)
- ClientUnit._FunRandomSquadExtra — DECLARES_PROPERTY → ClientUnit._FunRandomSquadExtra.funEventID (Runtime property descriptor)
- ClientUnit._FunRandomSquadExtra — INHERITS → __builtin__.tuple (Runtime class __bases__)
- ClientUnit — IMPORTS → Event (Runtime module namespace reference)
- ClientUnit — IMPORTS → struct (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:35Z | runtime_introspection | Read-only REPL inventory: 177 symbols and 163 relationships.
