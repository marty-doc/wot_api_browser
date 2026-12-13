# gui.battle_control.arena_info.arena_dp runtime API

- Module: gui.battle_control.arena_info.arena_dp
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:58Z
- Symbols: 199
- Resources: 0

## Runtime symbols

### gui.battle_control.arena_info.arena_dp

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ArenaDataProvider", 
    "EPIC_BATTLE_KEYS", 
    "IArenaDataProvider", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "MULTIPLE_TEAMS_TYPE", 
    "PLAYER_GUI_PROPS", 
    "PLAYER_RANK", 
    "TEAMS_IN_ARENA", 
    "_INVITATION_STATUS", 
    "_OP", 
    "_logger", 
    "absolute_import", 
    "arena_descrs", 
    "arena_vos", 
    "avatar_getter", 
    "dependency", 
    "first", 
    "iteritems", 
    "logging", 
    "operator", 
    "settings", 
    "squad_finder", 
    "viewvalues", 
    "vos_collections"
  ]
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "_ArenaDataProvider__accountVIDs", 
    "_ArenaDataProvider__addVehicleInfoVO", 
    "_ArenaDataProvider__avatarsVIDs", 
    "_ArenaDataProvider__checkRequiredData", 
    "_ArenaDataProvider__description", 
    "_ArenaDataProvider__findSquads", 
    "_ArenaDataProvider__getStateFlag", 
    "_ArenaDataProvider__invitationStatuses", 
    "_ArenaDataProvider__playerTeam", 
    "_ArenaDataProvider__playerVehicleID", 
    "_ArenaDataProvider__setPersonalDataOnce", 
    "_ArenaDataProvider__squadFinder", 
    "_ArenaDataProvider__teamsOnArena", 
    "_ArenaDataProvider__tryToGetRequiredData", 
    "_ArenaDataProvider__vInfoVOs", 
    "_ArenaDataProvider__vStatsVOs", 
    "addVehicleInfo", 
    "buildStatsData", 
    "buildVehiclesData", 
    "clear", 
    "clearInfo", 
    "clearStats", 
    "defaultInfo", 
    "getActiveVehiclesGenerator", 
    "getAlliesVehiclesNumber", 
    "getAllyTeams", 
    "getAllyVehiclesInfoIterator", 
    "getAttachedVehicleID", 
    "getEnemiesVehiclesNumber", 
    "getEnemyTeams", 
    "getMultiTeamsIndexes", 
    "getMultiTeamsType", 
    "getNumberOfSquads", 
    "getNumberOfTeam", 
    "getPersonalDescription", 
    "getPlayerGuiProps", 
    "getPlayerVehicleID", 
    "getReservesModifier", 
    "getSessionIDByVehID", 
    "getSquadSizes", 
    "getTeamIDsIterator", 
    "getTeamsOnArena", 
    "getVehIDByAccDBID", 
    "getVehIDBySessionID", 
    "getVehicleInfo", 
    "getVehicleStats", 
    "getVehiclesCountInPrebattle", 
    "getVehiclesInfoIterator", 
    "getVehiclesItemsGenerator", 
    "getVehiclesStatsIterator", 
    "getWinStatus", 
    "isAlly", 
    "isAllyTeam", 
    "isEnemyTeam", 
    "isGeneral", 
    "isMultipleTeams", 
    "isObserver", 
    "isPlayerObserver", 
    "isRequiredDataExists", 
    "isSquadMan", 
    "isTeamKiller", 
    "isVehiclePresented", 
    "lobbyContext", 
    "switchCurrentTeam", 
    "updateChatCommandState", 
    "updateGameModeSpecificStats", 
    "updateInvitationStatus", 
    "updatePlayerStatus", 
    "updateVehicleDogTag", 
    "updateVehicleInfo", 
    "updateVehicleInteractiveStats", 
    "updateVehicleSpottedStatus", 
    "updateVehicleStats", 
    "updateVehicleStatus"
  ], 
  "bases": [
    "skeletons.gui.battle_session.IArenaDataProvider"
  ]
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__addVehicleInfoVO

- Kind: method
- Signature: (self, vID, vInfoVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__checkRequiredData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__findSquads

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__getStateFlag

- Kind: method
- Signature: (self, vID, flagName, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__setPersonalDataOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__tryToGetRequiredData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.addVehicleInfo

- Kind: method
- Signature: (self, vehicleID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.buildStatsData

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.buildVehiclesData

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clearInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clearStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.defaultInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getActiveVehiclesGenerator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAlliesVehiclesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAllyTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAllyVehiclesInfoIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAttachedVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getEnemiesVehiclesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getEnemyTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getMultiTeamsIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getMultiTeamsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getNumberOfSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getNumberOfTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPersonalDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPlayerGuiProps

- Kind: method
- Signature: (self, vID, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPlayerVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getReservesModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getSessionIDByVehID

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getSquadSizes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getTeamIDsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getTeamsOnArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehIDByAccDBID

- Kind: method
- Signature: (self, accDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehIDBySessionID

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehicleStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesCountInPrebattle

- Kind: method
- Signature: (self, team, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesInfoIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesItemsGenerator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesStatsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getWinStatus

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isAlly

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isAllyTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isEnemyTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isGeneral

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isMultipleTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isObserver

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isPlayerObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isRequiredDataExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isSquadMan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isTeamKiller

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isVehiclePresented

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.switchCurrentTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateChatCommandState

- Kind: method
- Signature: (self, vID, chatCommandState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateGameModeSpecificStats

- Kind: method
- Signature: (self, vehicleID, isStatic, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateInvitationStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updatePlayerStatus

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleDogTag

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleInfo

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleInteractiveStats

- Kind: method
- Signature: (self, iStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleSpottedStatus

- Kind: method
- Signature: (self, vID, spottedStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleStats

- Kind: method
- Signature: (self, vID, vStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleStatus

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HAS_RESPAWNS", 
    "PHYSICAL_SECTOR", 
    "PLAYER_GROUP", 
    "RANK", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS"
}

### gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "addVehicleInfo", 
    "buildStatsData", 
    "buildVehiclesData", 
    "clear", 
    "clearInfo", 
    "clearStats", 
    "defaultInfo", 
    "getActiveVehiclesGenerator", 
    "getAlliesVehiclesNumber", 
    "getAllyTeams", 
    "getAllyVehiclesInfoIterator", 
    "getEnemiesVehiclesNumber", 
    "getEnemyTeams", 
    "getMultiTeamsIndexes", 
    "getMultiTeamsType", 
    "getNumberOfTeam", 
    "getPersonalDescription", 
    "getPlayerGuiProps", 
    "getPlayerVehicleID", 
    "getReservesModifier", 
    "getSessionIDByVehID", 
    "getSquadSizes", 
    "getTeamIDsIterator", 
    "getTeamsOnArena", 
    "getVehIDByAccDBID", 
    "getVehIDBySessionID", 
    "getVehicleInfo", 
    "getVehicleStats", 
    "getVehiclesCountInPrebattle", 
    "getVehiclesInfoIterator", 
    "getVehiclesItemsGenerator", 
    "getVehiclesStatsIterator", 
    "getWinStatus", 
    "isAlly", 
    "isAllyTeam", 
    "isEnemyTeam", 
    "isMultipleTeams", 
    "isObserver", 
    "isPlayerObserver", 
    "isRequiredDataExists", 
    "isSquadMan", 
    "isTeamKiller", 
    "updateChatCommandState", 
    "updateGameModeSpecificStats", 
    "updateInvitationStatus", 
    "updatePlayerStatus", 
    "updateVehicleInfo", 
    "updateVehicleInteractiveStats", 
    "updateVehicleStats", 
    "updateVehicleStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.addVehicleInfo

- Kind: method
- Signature: (self, vehicleID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.buildStatsData

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.buildVehiclesData

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clearInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clearStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.defaultInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getActiveVehiclesGenerator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAlliesVehiclesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAllyTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAllyVehiclesInfoIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getEnemiesVehiclesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getEnemyTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getMultiTeamsIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getMultiTeamsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getNumberOfTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPersonalDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPlayerGuiProps

- Kind: method
- Signature: (self, vID, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPlayerVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getReservesModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getSessionIDByVehID

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getSquadSizes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getTeamIDsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getTeamsOnArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehIDByAccDBID

- Kind: method
- Signature: (self, accDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehIDBySessionID

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehicleStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesCountInPrebattle

- Kind: method
- Signature: (self, team, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesInfoIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesItemsGenerator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesStatsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getWinStatus

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isAlly

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isAllyTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isEnemyTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isMultipleTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isObserver

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isPlayerObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isRequiredDataExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isSquadMan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isTeamKiller

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateChatCommandState

- Kind: method
- Signature: (self, vID, chatCommandState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateGameModeSpecificStats

- Kind: method
- Signature: (self, vehicleID, isStatic, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateInvitationStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updatePlayerStatus

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleInfo

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleInteractiveStats

- Kind: method
- Signature: (self, iStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleStats

- Kind: method
- Signature: (self, vID, vStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleStatus

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.MULTIPLE_TEAMS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FFA", 
    "MIXED", 
    "TDM", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_dp.PLAYER_RANK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CAPTAIN", 
    "DEFAULT_RANK", 
    "GENERAL", 
    "LIEUTENANT", 
    "MAJOR", 
    "MAX_RANK", 
    "NAMES", 
    "NO_RANK", 
    "PRIVATE", 
    "RANK_BY_NAME", 
    "SERGEANT", 
    "getPlayerRankByName"
  ], 
  "bases": []
}

### gui.battle_control.arena_info.arena_dp.PLAYER_RANK.getPlayerRankByName

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.PLAYER_RANK"
}

### gui.battle_control.arena_info.arena_dp.TEAMS_IN_ARENA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ANY_TEAM", 
    "MAX_TEAMS", 
    "MIN_TEAMS"
  ], 
  "bases": []
}

### gui.battle_control.arena_info.arena_dp._INVITATION_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FORBIDDEN_BY_RECEIVER", 
    "FORBIDDEN_BY_SENDER", 
    "NONE", 
    "RECEIVED_FROM", 
    "RECEIVED_INACTIVE", 
    "SENT_INACTIVE", 
    "SENT_TO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.battle_control.arena_info.arena_dp._OP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "INVITATION_DELIVERY_STATUS", 
    "NONE", 
    "PLAYER_STATUS", 
    "PREBATTLE_CHANGED", 
    "SORTING", 
    "VEHICLE_INFO", 
    "VEHICLE_ISTATS", 
    "VEHICLE_STATS", 
    "VEHICLE_STATUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.battle_control.arena_info.arena_dp._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.battle_control.arena_info.arena_dp.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.arena_info.arena_dp.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.arena_info.arena_dp.viewvalues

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

- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__addVehicleInfoVO (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__checkRequiredData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__findSquads (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__getStateFlag (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__setPersonalDataOnce (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__tryToGetRequiredData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.buildStatsData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.buildVehiclesData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clearInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clearStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.defaultInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getActiveVehiclesGenerator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAlliesVehiclesNumber (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAllyTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAllyVehiclesInfoIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAttachedVehicleID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getEnemiesVehiclesNumber (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getEnemyTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getMultiTeamsIndexes (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getMultiTeamsType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getNumberOfSquads (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getNumberOfTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPersonalDescription (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPlayerGuiProps (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPlayerVehicleID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getReservesModifier (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getSessionIDByVehID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getSquadSizes (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getTeamIDsIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getTeamsOnArena (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehIDByAccDBID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehIDBySessionID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehicleStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesCountInPrebattle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesInfoIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesItemsGenerator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesStatsIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getWinStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isAlly (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isAllyTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isEnemyTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isGeneral (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isMultipleTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isObserver (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isPlayerObserver (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isRequiredDataExists (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isSquadMan (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isTeamKiller (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isVehiclePresented (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.switchCurrentTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateChatCommandState (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateGameModeSpecificStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateInvitationStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updatePlayerStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleDogTag (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleInteractiveStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleSpottedStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — INHERITS → skeletons.gui.battle_session.IArenaDataProvider (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS.getKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS.getSortingKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.buildStatsData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.buildVehiclesData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clearInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clearStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.defaultInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getActiveVehiclesGenerator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAlliesVehiclesNumber (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAllyTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAllyVehiclesInfoIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getEnemiesVehiclesNumber (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getEnemyTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getMultiTeamsIndexes (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getMultiTeamsType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getNumberOfTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPersonalDescription (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPlayerGuiProps (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPlayerVehicleID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getReservesModifier (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getSessionIDByVehID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getSquadSizes (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getTeamIDsIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getTeamsOnArena (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehIDByAccDBID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehIDBySessionID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehicleStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesCountInPrebattle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesInfoIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesItemsGenerator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesStatsIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getWinStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isAlly (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isAllyTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isEnemyTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isMultipleTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isObserver (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isPlayerObserver (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isRequiredDataExists (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isSquadMan (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isTeamKiller (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateChatCommandState (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateGameModeSpecificStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateInvitationStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updatePlayerStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleInteractiveStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_dp.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_dp.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.MULTIPLE_TEAMS_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.PLAYER_RANK — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.PLAYER_RANK.getPlayerRankByName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp._INVITATION_STATUS — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp._OP — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.arena_info.arena_dp — IMPORTS → gui.battle_control.arena_info.arena_descrs (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp — IMPORTS → gui.battle_control.arena_info.arena_vos (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp — IMPORTS → gui.battle_control.arena_info.settings (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp — IMPORTS → gui.battle_control.arena_info.squad_finder (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp — IMPORTS → gui.battle_control.arena_info.vos_collections (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:58Z | runtime_introspection | Read-only REPL inventory: 199 symbols and 202 relationships.
