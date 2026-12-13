# AccountUnitAPI runtime API

- Module: AccountUnitAPI
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:52Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### AccountUnitAPI

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AccountUnitAPI", 
    "CLIENT_UNIT_CMD", 
    "INV_ID_CLEAR_VEHICLE", 
    "IS_DEVELOPMENT", 
    "LOG_DEBUG", 
    "PREBATTLE_TYPE", 
    "TOptional", 
    "UNIT_API", 
    "UNIT_API_NAMES", 
    "UNIT_SLOT", 
    "UnitClientAPI", 
    "UnitRosterSlot", 
    "absolute_import", 
    "getOriginalRequestID", 
    "getUnitApiID", 
    "json", 
    "makeServerRequestID", 
    "viewitems"
  ]
}

### AccountUnitAPI.AccountUnitAPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "create", 
    "createEx", 
    "doCmd", 
    "join", 
    "joinEx", 
    "sendInvites", 
    "setRosterSlots"
  ], 
  "bases": []
}

### AccountUnitAPI.AccountUnitAPI.create

- Kind: method
- Signature: (self, requestID, prebattleType, eventArg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.AccountUnitAPI"
}

### AccountUnitAPI.AccountUnitAPI.createEx

- Kind: method
- Signature: (self, requestID, prebattleType, param32, param64, paramStr, paramPython)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.AccountUnitAPI"
}

### AccountUnitAPI.AccountUnitAPI.doCmd

- Kind: method
- Signature: (self, requestID, unitMgrID, cmdID, param32, param64, paramString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.AccountUnitAPI"
}

### AccountUnitAPI.AccountUnitAPI.join

- Kind: method
- Signature: (self, requestID, unitMgrID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.AccountUnitAPI"
}

### AccountUnitAPI.AccountUnitAPI.joinEx

- Kind: method
- Signature: (self, requestID, unitMgrID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.AccountUnitAPI"
}

### AccountUnitAPI.AccountUnitAPI.sendInvites

- Kind: method
- Signature: (self, requestID, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.AccountUnitAPI"
}

### AccountUnitAPI.AccountUnitAPI.setRosterSlots

- Kind: method
- Signature: (self, requestID, unitMgrID, rosterSlotKeys, rosterSlotValues)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.AccountUnitAPI"
}

### AccountUnitAPI.CLIENT_UNIT_CMD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ASSIGN_UNIT_MEMBER", 
    "CHANGE_FUN_EVENT_ID", 
    "CLOSE_UNIT_SLOT", 
    "FIT_UNIT_MEMBER", 
    "GIVE_LEADERSHIP", 
    "KICK_UNIT_PLAYER", 
    "LEAVE_UNIT", 
    "LOCK_UNIT", 
    "NONE", 
    "OPEN_UNIT", 
    "REASSIGN_UNIT_MEMBER", 
    "SET_ARENA_TYPE", 
    "SET_COMP7_LIGHT_SQUAD_SIZE", 
    "SET_GAMEPLAYS_MASK", 
    "SET_LS_UNIT_DIFFICULTY_LEVEL", 
    "SET_ROSTER_SLOT", 
    "SET_SQUAD_SIZE", 
    "SET_UNIT_COMMENT", 
    "SET_UNIT_DEV_MODE", 
    "SET_UNIT_MEMBER", 
    "SET_UNIT_MEMBER_READY", 
    "SET_UNIT_VEHICLE", 
    "SET_UNIT_VEHICLE_TYPE", 
    "SET_VEHICLE_LIST", 
    "START_AUTO_SEARCH", 
    "START_UNIT_BATTLE", 
    "STOP_AUTO_SEARCH", 
    "STOP_UNIT_BATTLE"
  ], 
  "bases": []
}

### AccountUnitAPI.INV_ID_CLEAR_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountUnitAPI.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### AccountUnitAPI.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AccountUnitAPI.PREBATTLE_TYPE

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

### AccountUnitAPI.UNIT_API

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLIENT", 
    "EXTERNAL_API", 
    "NONE", 
    "TMS", 
    "WGSH"
  ], 
  "bases": []
}

### AccountUnitAPI.UNIT_SLOT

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

### AccountUnitAPI.UnitClientAPI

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

### AccountUnitAPI.UnitClientAPI._callAPI

- Kind: method
- Signature: (self, methodName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI._callUnitAPI

- Kind: method
- Signature: (self, methodName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI._doCreate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI._doUnitCmd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.assign

- Kind: method
- Signature: (self, playerID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.closeSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.createBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.createEpicSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.createEventSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.createFunRandomSquad

- Kind: method
- Signature: (self, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.createMapboxSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.createSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.createSquadByPrbType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.createSquadByQueueType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.doUnitCmd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.fit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.getUnitMgrID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.giveLeadership

- Kind: method
- Signature: (self, memberDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.invite

- Kind: method
- Signature: (self, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.kick

- Kind: method
- Signature: (self, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.lockUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.openUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.reassign

- Kind: method
- Signature: (self, playerID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.setAllRosterSlots

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.setArenaType

- Kind: method
- Signature: (self, arenaTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.setComment

- Kind: method
- Signature: (self, strComment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.setDevMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.setGameplaysMask

- Kind: method
- Signature: (self, gameplaysMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.setMember

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.setReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.setRosterSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.setVehicleList

- Kind: method
- Signature: (self, vehicleList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.setVehicleType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.startAutoSearch

- Kind: method
- Signature: (self, userFilterFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.startBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.stopAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.stopBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.unassign

- Kind: method
- Signature: (self, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitClientAPI.unfit

- Kind: method
- Signature: (self, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountUnitAPI.UnitClientAPI"
}

### AccountUnitAPI.UnitRosterSlot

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

### AccountUnitAPI.getOriginalRequestID

- Kind: function
- Signature: (serverRequestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AccountUnitAPI.getUnitApiID

- Kind: function
- Signature: (serverRequestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AccountUnitAPI.makeServerRequestID

- Kind: function
- Signature: (unitApiID, webRequestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AccountUnitAPI.viewitems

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

- AccountUnitAPI.AccountUnitAPI — DECLARES_METHOD → AccountUnitAPI.AccountUnitAPI.create (Runtime class dictionary)
- AccountUnitAPI.AccountUnitAPI — DECLARES_METHOD → AccountUnitAPI.AccountUnitAPI.createEx (Runtime class dictionary)
- AccountUnitAPI.AccountUnitAPI — DECLARES_METHOD → AccountUnitAPI.AccountUnitAPI.doCmd (Runtime class dictionary)
- AccountUnitAPI.AccountUnitAPI — DECLARES_METHOD → AccountUnitAPI.AccountUnitAPI.join (Runtime class dictionary)
- AccountUnitAPI.AccountUnitAPI — DECLARES_METHOD → AccountUnitAPI.AccountUnitAPI.joinEx (Runtime class dictionary)
- AccountUnitAPI.AccountUnitAPI — DECLARES_METHOD → AccountUnitAPI.AccountUnitAPI.sendInvites (Runtime class dictionary)
- AccountUnitAPI.AccountUnitAPI — DECLARES_METHOD → AccountUnitAPI.AccountUnitAPI.setRosterSlots (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI._callAPI (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI._callUnitAPI (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI._doCreate (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI._doUnitCmd (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.assign (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.closeSlot (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.create (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.createBattleRoyaleSquad (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.createEpicSquad (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.createEventSquad (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.createFunRandomSquad (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.createMapboxSquad (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.createSquad (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.createSquadByPrbType (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.createSquadByQueueType (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.doUnitCmd (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.fit (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.getUnitMgrID (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.giveLeadership (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.invite (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.join (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.kick (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.leave (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.lockUnit (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.openUnit (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.reassign (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.setAllRosterSlots (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.setArenaType (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.setComment (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.setDevMode (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.setGameplaysMask (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.setMember (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.setReady (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.setRosterSlot (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.setVehicle (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.setVehicleList (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.setVehicleType (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.startAutoSearch (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.startBattle (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.stopAutoSearch (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.stopBattle (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.unassign (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — DECLARES_METHOD → AccountUnitAPI.UnitClientAPI.unfit (Runtime class dictionary)
- AccountUnitAPI.UnitClientAPI — INHERITS → __builtin__.object (Runtime class __bases__)
- AccountUnitAPI.UnitRosterSlot — INHERITS → UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- AccountUnitAPI — IMPORTS → json (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:13Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 53 relationships.
