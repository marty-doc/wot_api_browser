# gui.prb_control.items.prb_items runtime API

- Module: gui.prb_control.items.prb_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:03Z
- Symbols: 371
- Resources: 0

## Runtime symbols

### gui.prb_control.items.prb_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BadgesHelper", 
    "ILobbyContext", 
    "OVERRIDDEN_BADGE", 
    "PREBATTLE_ACCOUNT_STATE", 
    "PREBATTLE_PLAYERS_SORT_TYPES", 
    "PREBATTLE_TEAM_STATE", 
    "PlayerPrbInfo", 
    "PlayersStateStats", 
    "PrbPropsInfo", 
    "SortKey", 
    "TeamStateInfo", 
    "Vehicle", 
    "_PREBATTLE_PLAYERS_SORT_KEYS", 
    "_PrebattlePalyersByStateSortKey", 
    "_PrebattlePlayersByNameSortKey", 
    "_PrebattlePlayersByVehicleSortKey", 
    "_PrebattlePlayersObserversToBottomSortKey", 
    "_PrebattlePlayersRegularSortKey", 
    "_PrebattlePlayersSortKey", 
    "cmp", 
    "dependency", 
    "getAccountDatabaseID", 
    "getOrderByVehicleClass", 
    "getPlayerID", 
    "getPlayersSortKey", 
    "namedtuple"
  ]
}

### gui.prb_control.items.prb_items.BadgesHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BadgesHelper__getBadgeExtraInfo", 
    "_BadgesHelper__getBadgeID", 
    "_BadgesHelper__getSelectedBadges", 
    "getBadge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.prb_items.BadgesHelper._BadgesHelper__getBadgeExtraInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.BadgesHelper"
}

### gui.prb_control.items.prb_items.BadgesHelper._BadgesHelper__getBadgeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.BadgesHelper"
}

### gui.prb_control.items.prb_items.BadgesHelper._BadgesHelper__getSelectedBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.BadgesHelper"
}

### gui.prb_control.items.prb_items.BadgesHelper.getBadge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.BadgesHelper"
}

### gui.prb_control.items.prb_items.ILobbyContext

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

### gui.prb_control.items.prb_items.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.ILobbyContext"
}

### gui.prb_control.items.prb_items.OVERRIDDEN_BADGE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ENHANCEMENTS_LEVEL_1", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.prb_items.PREBATTLE_ACCOUNT_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AFK", 
    "IN_BATTLE", 
    "MAIN_STATE_MASK", 
    "NOT_READY", 
    "OFFLINE", 
    "READY", 
    "UNKNOWN"
  ], 
  "bases": []
}

### gui.prb_control.items.prb_items.PREBATTLE_PLAYERS_SORT_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BY_PLAYER_NAME", 
    "BY_STATE", 
    "BY_VEHICLE", 
    "OBSERVERS_TO_BOTTOM", 
    "REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.prb_items.PREBATTLE_TEAM_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LOCKED", 
    "NOT_READY", 
    "READY"
  ], 
  "bases": []
}

### gui.prb_control.items.prb_items.PlayerPrbInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "accID", 
    "badges", 
    "clanAbbrev", 
    "clanDBID", 
    "dbID", 
    "getBadge", 
    "getEnhancementModules", 
    "getEnhancementVisibility", 
    "getFullName", 
    "getVehicle", 
    "group", 
    "igrType", 
    "inBattle", 
    "isCreator", 
    "isCurrentPlayer", 
    "isOffline", 
    "isReady", 
    "isVehicleSpecified", 
    "lobbyContext", 
    "name", 
    "regionCode", 
    "role", 
    "roster", 
    "state", 
    "time", 
    "vehCompDescr", 
    "vehEnhancements"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.prb_items.PlayerPrbInfo.getBadge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.PlayerPrbInfo"
}

### gui.prb_control.items.prb_items.PlayerPrbInfo.getEnhancementModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.PlayerPrbInfo"
}

### gui.prb_control.items.prb_items.PlayerPrbInfo.getEnhancementVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.PlayerPrbInfo"
}

### gui.prb_control.items.prb_items.PlayerPrbInfo.getFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.PlayerPrbInfo"
}

### gui.prb_control.items.prb_items.PlayerPrbInfo.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.PlayerPrbInfo"
}

### gui.prb_control.items.prb_items.PlayerPrbInfo.inBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.PlayerPrbInfo"
}

### gui.prb_control.items.prb_items.PlayerPrbInfo.isCurrentPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.PlayerPrbInfo"
}

### gui.prb_control.items.prb_items.PlayerPrbInfo.isOffline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.PlayerPrbInfo"
}

### gui.prb_control.items.prb_items.PlayerPrbInfo.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.PlayerPrbInfo"
}

### gui.prb_control.items.prb_items.PlayerPrbInfo.isVehicleSpecified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.PlayerPrbInfo"
}

### gui.prb_control.items.prb_items.PlayersStateStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PlayersStateStats(notReadyCount, haveInBattle, playersCount, limitMaxCount)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "haveInBattle", 
    "limitMaxCount", 
    "notReadyCount", 
    "playersCount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.items.prb_items.PlayersStateStats._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.PlayersStateStats"
}

### gui.prb_control.items.prb_items.PlayersStateStats._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PlayersStateStats object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.PlayersStateStats"
}

### gui.prb_control.items.prb_items.PlayersStateStats._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PlayersStateStats object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.PlayersStateStats"
}

### gui.prb_control.items.prb_items.PlayersStateStats.haveInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.PlayersStateStats"
}

### gui.prb_control.items.prb_items.PlayersStateStats.limitMaxCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.PlayersStateStats"
}

### gui.prb_control.items.prb_items.PlayersStateStats.notReadyCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.PlayersStateStats"
}

### gui.prb_control.items.prb_items.PlayersStateStats.playersCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.PlayersStateStats"
}

### gui.prb_control.items.prb_items.PrbPropsInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "battlesCount", 
    "createTime", 
    "getBattlesScore", 
    "teamsPositions", 
    "wins"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.prb_items.PrbPropsInfo.getBattlesScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.PrbPropsInfo"
}

### gui.prb_control.items.prb_items.SortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.prb_items.SortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.SortKey"
}

### gui.prb_control.items.prb_items.TeamStateInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "isInQueue", 
    "isLocked", 
    "isNotReady", 
    "isReady", 
    "state"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.prb_items.TeamStateInfo.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.TeamStateInfo"
}

### gui.prb_control.items.prb_items.TeamStateInfo.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.TeamStateInfo"
}

### gui.prb_control.items.prb_items.TeamStateInfo.isNotReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.TeamStateInfo"
}

### gui.prb_control.items.prb_items.TeamStateInfo.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.TeamStateInfo"
}

### gui.prb_control.items.prb_items.Vehicle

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

### gui.prb_control.items.prb_items.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.prb_items.Vehicle"
}

### gui.prb_control.items.prb_items._PrebattlePalyersByStateSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.prb_control.items.prb_items._PrebattlePlayersSortKey"
  ]
}

### gui.prb_control.items.prb_items._PrebattlePalyersByStateSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items._PrebattlePalyersByStateSortKey"
}

### gui.prb_control.items.prb_items._PrebattlePlayersByNameSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.prb_control.items.prb_items._PrebattlePlayersSortKey"
  ]
}

### gui.prb_control.items.prb_items._PrebattlePlayersByNameSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items._PrebattlePlayersByNameSortKey"
}

### gui.prb_control.items.prb_items._PrebattlePlayersByVehicleSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.prb_control.items.prb_items._PrebattlePlayersSortKey"
  ]
}

### gui.prb_control.items.prb_items._PrebattlePlayersByVehicleSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items._PrebattlePlayersByVehicleSortKey"
}

### gui.prb_control.items.prb_items._PrebattlePlayersObserversToBottomSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.prb_control.items.prb_items._PrebattlePlayersSortKey"
  ]
}

### gui.prb_control.items.prb_items._PrebattlePlayersObserversToBottomSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items._PrebattlePlayersObserversToBottomSortKey"
}

### gui.prb_control.items.prb_items._PrebattlePlayersRegularSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.prb_control.items.prb_items._PrebattlePlayersSortKey"
  ]
}

### gui.prb_control.items.prb_items._PrebattlePlayersRegularSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items._PrebattlePlayersRegularSortKey"
}

### gui.prb_control.items.prb_items._PrebattlePlayersSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_playerNameComparator", 
    "_vehicleTypeComparator", 
    "player"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

### gui.prb_control.items.prb_items._PrebattlePlayersSortKey._playerNameComparator

- Kind: method
- Signature: (cls, player, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items._PrebattlePlayersSortKey"
}

### gui.prb_control.items.prb_items._PrebattlePlayersSortKey._vehicleTypeComparator

- Kind: method
- Signature: (cls, player, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_items._PrebattlePlayersSortKey"
}

### gui.prb_control.items.prb_items.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.items.prb_items.getAccountDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.items.prb_items.getOrderByVehicleClass

- Kind: function
- Signature: (className=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.items.prb_items.getPlayerID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.items.prb_items.getPlayersSortKey

- Kind: function
- Signature: (playerSortKeyType=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.items.prb_items.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.prb_control.items.prb_items.BadgesHelper — DECLARES_METHOD → gui.prb_control.items.prb_items.BadgesHelper._BadgesHelper__getBadgeExtraInfo (Runtime class dictionary)
- gui.prb_control.items.prb_items.BadgesHelper — DECLARES_METHOD → gui.prb_control.items.prb_items.BadgesHelper._BadgesHelper__getBadgeID (Runtime class dictionary)
- gui.prb_control.items.prb_items.BadgesHelper — DECLARES_METHOD → gui.prb_control.items.prb_items.BadgesHelper._BadgesHelper__getSelectedBadges (Runtime class dictionary)
- gui.prb_control.items.prb_items.BadgesHelper — DECLARES_METHOD → gui.prb_control.items.prb_items.BadgesHelper.getBadge (Runtime class dictionary)
- gui.prb_control.items.prb_items.BadgesHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.prb_items.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_PROPERTY → gui.prb_control.items.prb_items.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.items.prb_items.ILobbyContext — DECLARES_PROPERTY → gui.prb_control.items.prb_items.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.items.prb_items.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_items.OVERRIDDEN_BADGE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_items.PREBATTLE_PLAYERS_SORT_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_items.PlayerPrbInfo.getBadge (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_items.PlayerPrbInfo.getEnhancementModules (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_items.PlayerPrbInfo.getEnhancementVisibility (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_items.PlayerPrbInfo.getFullName (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_items.PlayerPrbInfo.getVehicle (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_items.PlayerPrbInfo.inBattle (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_items.PlayerPrbInfo.isCurrentPlayer (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_items.PlayerPrbInfo.isOffline (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_items.PlayerPrbInfo.isReady (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_items.PlayerPrbInfo.isVehicleSpecified (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayerPrbInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_items.PlayersStateStats — DECLARES_METHOD → gui.prb_control.items.prb_items.PlayersStateStats._asdict (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayersStateStats — DECLARES_METHOD → gui.prb_control.items.prb_items.PlayersStateStats._make (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayersStateStats — DECLARES_METHOD → gui.prb_control.items.prb_items.PlayersStateStats._replace (Runtime class dictionary)
- gui.prb_control.items.prb_items.PlayersStateStats — DECLARES_PROPERTY → gui.prb_control.items.prb_items.PlayersStateStats.haveInBattle (Runtime property descriptor)
- gui.prb_control.items.prb_items.PlayersStateStats — DECLARES_PROPERTY → gui.prb_control.items.prb_items.PlayersStateStats.limitMaxCount (Runtime property descriptor)
- gui.prb_control.items.prb_items.PlayersStateStats — DECLARES_PROPERTY → gui.prb_control.items.prb_items.PlayersStateStats.notReadyCount (Runtime property descriptor)
- gui.prb_control.items.prb_items.PlayersStateStats — DECLARES_PROPERTY → gui.prb_control.items.prb_items.PlayersStateStats.playersCount (Runtime property descriptor)
- gui.prb_control.items.prb_items.PlayersStateStats — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.items.prb_items.PrbPropsInfo — DECLARES_METHOD → gui.prb_control.items.prb_items.PrbPropsInfo.getBattlesScore (Runtime class dictionary)
- gui.prb_control.items.prb_items.PrbPropsInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_items.SortKey — DECLARES_METHOD → gui.prb_control.items.prb_items.SortKey._cmp (Runtime class dictionary)
- gui.prb_control.items.prb_items.SortKey — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_items.TeamStateInfo — DECLARES_METHOD → gui.prb_control.items.prb_items.TeamStateInfo.isInQueue (Runtime class dictionary)
- gui.prb_control.items.prb_items.TeamStateInfo — DECLARES_METHOD → gui.prb_control.items.prb_items.TeamStateInfo.isLocked (Runtime class dictionary)
- gui.prb_control.items.prb_items.TeamStateInfo — DECLARES_METHOD → gui.prb_control.items.prb_items.TeamStateInfo.isNotReady (Runtime class dictionary)
- gui.prb_control.items.prb_items.TeamStateInfo — DECLARES_METHOD → gui.prb_control.items.prb_items.TeamStateInfo.isReady (Runtime class dictionary)
- gui.prb_control.items.prb_items.TeamStateInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._buildCrew (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._compare (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._getDescriptor (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._getShortInfo (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._mayPurchase (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle._sortByType (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.clearCustomState (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.copyCrew (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getAnchors (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getCustomState (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getMechanics (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getOutfit (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getRentPackage (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getShopIcon (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getState (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.hasLockMode (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.hasOutfit (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.hasStyle (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.initCrew (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.installPostProgression (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.isGroupReady (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.mayPurchase (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.mayRent (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.mayRestore (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.setCustomState (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_METHOD → gui.prb_control.items.prb_items.Vehicle.setOutfits (Runtime class dictionary)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.battleAbilities (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.battleBoosters (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.bonuses (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.buyPrices (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.canSell (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.canTradeIn (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.canTradeOff (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.chassis (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.clanLock (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.compactDescr (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.consumables (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.crew (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.crewIndices (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.discountPercentage (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.engine (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.fuelTank (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.fullDescription (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.groupIDs (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.gun (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.hasConsumables (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.hasCrew (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.hasShells (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.hasTurrets (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.health (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.icon (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.iconContour (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.iconSmall (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.iconUnique (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.invID (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isAlive (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isBroken (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isCollectible (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isCrewFull (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isDisabled (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isElite (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isEvent (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isExternalRent (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isFavorite (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isFullyElite (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isInBattle (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isInUnit (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isLocked (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isModeHidden (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isObserver (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isPremium (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isPurchased (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isRentable (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isRented (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isScout (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isSecret (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isSelected (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isSpecial (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isTelecom (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isUnique (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isWotPlus (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.isXPToTman (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.lastCrew (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.level (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.lock (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.longUserName (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.minRentDuration (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.minRentPrice (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.miscAttrs (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.modelState (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.modules (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.name (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.optDevices (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.outfits (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.postProgression (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.radio (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.rentCompensation (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.rentPackages (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.repairCost (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.restorePrice (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.role (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.roleActions (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.roleLabel (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.searchableUserName (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.settings (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.setupLayouts (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.shells (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.shortUserName (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.tags (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.turret (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.type (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.typeDescr (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.typeUserName (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.unlockedBy (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.userName (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — DECLARES_PROPERTY → gui.prb_control.items.prb_items.Vehicle.xp (Runtime property descriptor)
- gui.prb_control.items.prb_items.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.prb_control.items.prb_items._PrebattlePalyersByStateSortKey — DECLARES_METHOD → gui.prb_control.items.prb_items._PrebattlePalyersByStateSortKey._cmp (Runtime class dictionary)
- gui.prb_control.items.prb_items._PrebattlePalyersByStateSortKey — INHERITS → gui.prb_control.items.prb_items._PrebattlePlayersSortKey (Runtime class __bases__)
- gui.prb_control.items.prb_items._PrebattlePlayersByNameSortKey — DECLARES_METHOD → gui.prb_control.items.prb_items._PrebattlePlayersByNameSortKey._cmp (Runtime class dictionary)
- gui.prb_control.items.prb_items._PrebattlePlayersByNameSortKey — INHERITS → gui.prb_control.items.prb_items._PrebattlePlayersSortKey (Runtime class __bases__)
- gui.prb_control.items.prb_items._PrebattlePlayersByVehicleSortKey — DECLARES_METHOD → gui.prb_control.items.prb_items._PrebattlePlayersByVehicleSortKey._cmp (Runtime class dictionary)
- gui.prb_control.items.prb_items._PrebattlePlayersByVehicleSortKey — INHERITS → gui.prb_control.items.prb_items._PrebattlePlayersSortKey (Runtime class __bases__)
- gui.prb_control.items.prb_items._PrebattlePlayersObserversToBottomSortKey — DECLARES_METHOD → gui.prb_control.items.prb_items._PrebattlePlayersObserversToBottomSortKey._cmp (Runtime class dictionary)
- gui.prb_control.items.prb_items._PrebattlePlayersObserversToBottomSortKey — INHERITS → gui.prb_control.items.prb_items._PrebattlePlayersSortKey (Runtime class __bases__)
- gui.prb_control.items.prb_items._PrebattlePlayersRegularSortKey — DECLARES_METHOD → gui.prb_control.items.prb_items._PrebattlePlayersRegularSortKey._cmp (Runtime class dictionary)
- gui.prb_control.items.prb_items._PrebattlePlayersRegularSortKey — INHERITS → gui.prb_control.items.prb_items._PrebattlePlayersSortKey (Runtime class __bases__)
- gui.prb_control.items.prb_items._PrebattlePlayersSortKey — DECLARES_METHOD → gui.prb_control.items.prb_items._PrebattlePlayersSortKey._playerNameComparator (Runtime class dictionary)
- gui.prb_control.items.prb_items._PrebattlePlayersSortKey — DECLARES_METHOD → gui.prb_control.items.prb_items._PrebattlePlayersSortKey._vehicleTypeComparator (Runtime class dictionary)
- gui.prb_control.items.prb_items._PrebattlePlayersSortKey — INHERITS → gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.prb_control.items.prb_items — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:03Z | runtime_introspection | Read-only REPL inventory: 371 symbols and 363 relationships.
