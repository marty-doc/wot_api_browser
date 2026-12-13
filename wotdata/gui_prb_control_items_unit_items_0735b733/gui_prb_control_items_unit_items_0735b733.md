# gui.prb_control.items.unit_items runtime API

- Module: gui.prb_control.items.unit_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:03Z
- Symbols: 166
- Resources: 0

## Runtime symbols

### gui.prb_control.items.unit_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BadgesHelper", 
    "CREATOR_SLOT_INDEX", 
    "DynamicRosterSettings", 
    "IItemsCache", 
    "ILobbyContext", 
    "LOG_ERROR", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "PREBATTLE_TYPE", 
    "PlayerUnitInfo", 
    "PredefinedRosterSettings", 
    "REQ_CRITERIA", 
    "ROSTER_TYPE", 
    "ROSTER_TYPE_TO_CLASS", 
    "ReprInjector", 
    "SlotInfo", 
    "SlotState", 
    "SoftException", 
    "SortKey", 
    "SupportedRosterSettings", 
    "UNIT_FLAGS", 
    "UNIT_ROLE", 
    "UnitCandidatesSortKey", 
    "UnitFlags", 
    "UnitFullData", 
    "UnitRosterSettings", 
    "UnitStats", 
    "VehicleInfo", 
    "_SUPPORTED_ROSTER_SETTINGS", 
    "cmp", 
    "copy", 
    "dependency", 
    "getAccountDatabaseID", 
    "itertools", 
    "namedtuple", 
    "weakref"
  ]
}

### gui.prb_control.items.unit_items.BadgesHelper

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

### gui.prb_control.items.unit_items.BadgesHelper._BadgesHelper__getBadgeExtraInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.BadgesHelper"
}

### gui.prb_control.items.unit_items.BadgesHelper._BadgesHelper__getBadgeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.BadgesHelper"
}

### gui.prb_control.items.unit_items.BadgesHelper._BadgesHelper__getSelectedBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.BadgesHelper"
}

### gui.prb_control.items.unit_items.BadgesHelper.getBadge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.BadgesHelper"
}

### gui.prb_control.items.unit_items.CREATOR_SLOT_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.items.unit_items.DynamicRosterSettings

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

### gui.prb_control.items.unit_items.DynamicRosterSettings._extractSettings

- Kind: method
- Signature: (self, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.DynamicRosterSettings"
}

### gui.prb_control.items.unit_items.IItemsCache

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

### gui.prb_control.items.unit_items.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.IItemsCache"
}

### gui.prb_control.items.unit_items.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.IItemsCache"
}

### gui.prb_control.items.unit_items.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.IItemsCache"
}

### gui.prb_control.items.unit_items.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.IItemsCache"
}

### gui.prb_control.items.unit_items.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.IItemsCache"
}

### gui.prb_control.items.unit_items.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.IItemsCache"
}

### gui.prb_control.items.unit_items.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.IItemsCache"
}

### gui.prb_control.items.unit_items.ILobbyContext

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

### gui.prb_control.items.unit_items.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ILobbyContext"
}

### gui.prb_control.items.unit_items.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.items.unit_items.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.items.unit_items.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.items.unit_items.PREBATTLE_TYPE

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

### gui.prb_control.items.unit_items.PlayerUnitInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "accID", 
    "accountWTR", 
    "badges", 
    "canAssignToSlot", 
    "clanAbbrev", 
    "clanDBID", 
    "dbID", 
    "extraData", 
    "getAvailableSlots", 
    "getBadge", 
    "getExtraData", 
    "getFullName", 
    "getRegion", 
    "getSlotsToVehicles", 
    "getTimeJoin", 
    "getVehiclesCDs", 
    "getVehiclesToSlot", 
    "getVehiclesToSlots", 
    "hasPremium", 
    "igrType", 
    "isCommander", 
    "isCurrentPlayer", 
    "isFinishAssembling", 
    "isInArena", 
    "isInQueue", 
    "isInSearch", 
    "isInSlot", 
    "isInvite", 
    "isLegionary", 
    "isOffline", 
    "isReady", 
    "itemsCache", 
    "lobbyContext", 
    "name", 
    "rating", 
    "regionCode", 
    "role", 
    "slotIdx", 
    "timeJoin", 
    "unit", 
    "unitMgrID", 
    "vehDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.canAssignToSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.getAvailableSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.getBadge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.getExtraData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.getRegion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.getSlotsToVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.getTimeJoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.getVehiclesToSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.getVehiclesToSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.isCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.isCurrentPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.isFinishAssembling

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.isInArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.isInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.isLegionary

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PlayerUnitInfo.isOffline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.PlayerUnitInfo"
}

### gui.prb_control.items.unit_items.PredefinedRosterSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.items.unit_items.UnitRosterSettings"
  ]
}

### gui.prb_control.items.unit_items.REQ_CRITERIA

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

### gui.prb_control.items.unit_items.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

### gui.prb_control.items.unit_items.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

### gui.prb_control.items.unit_items.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

### gui.prb_control.items.unit_items.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

### gui.prb_control.items.unit_items.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

### gui.prb_control.items.unit_items.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

### gui.prb_control.items.unit_items.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.REQ_CRITERIA"
}

### gui.prb_control.items.unit_items.ROSTER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_ROYALE_ROSTER", 
    "COMP7_LIGHT_ROSTER", 
    "COMP7_ROSTER", 
    "EPIC_ROSTER", 
    "EVENT_ROSTER", 
    "FALLOUT_CLASSIC_ROSTER", 
    "FALLOUT_MULTITEAM_ROSTER", 
    "FUN_RANDOM_ROSTER", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX_ROSTER", 
    "SPEC_ROSTER", 
    "SQUAD_ROSTER", 
    "STRONGHOLD_ROSTER", 
    "TOURNAMENT_ROSTER", 
    "UNIT_ROSTER", 
    "_MASK"
  ], 
  "bases": []
}

### gui.prb_control.items.unit_items.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.unit_items.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ReprInjector"
}

### gui.prb_control.items.unit_items.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.ReprInjector"
}

### gui.prb_control.items.unit_items.SlotInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "index", 
    "player", 
    "profileVehicle", 
    "state", 
    "vehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.unit_items.SlotState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "isClosed", 
    "isFree"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.unit_items.SoftException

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

### gui.prb_control.items.unit_items.SortKey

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

### gui.prb_control.items.unit_items.SortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.SortKey"
}

### gui.prb_control.items.unit_items.SupportedRosterSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "last", 
    "list"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.unit_items.SupportedRosterSettings.last

- Kind: method
- Signature: (cls, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.SupportedRosterSettings"
}

### gui.prb_control.items.unit_items.SupportedRosterSettings.list

- Kind: method
- Signature: (cls, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.SupportedRosterSettings"
}

### gui.prb_control.items.unit_items.UNIT_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ARENA_FINISHED", 
    "CHANGED_STATE_ASQ", 
    "DEFAULT", 
    "DEV_MODE", 
    "EXTERNAL_LEGIONARIES_MATCHING", 
    "FINISH_ASSEMBLING", 
    "INVITE_ONLY", 
    "IN_ARENA", 
    "IN_PRE_ARENA", 
    "IN_QUEUE", 
    "IN_ROSTER_WAIT", 
    "IN_SEARCH", 
    "IS_DYNAMIC", 
    "IS_EXTERNAL_LOCK", 
    "KEEP_OFFLINE_ROSTER", 
    "LOCKED", 
    "MODAL_STATES", 
    "PRE_QUEUE", 
    "PRE_SEARCH", 
    "RATED_BATTLE_FORBIDDEN", 
    "SORTIES_FORBIDDEN"
  ], 
  "bases": []
}

### gui.prb_control.items.unit_items.UNIT_ROLE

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

### gui.prb_control.items.unit_items.UnitCandidatesSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_cmp", 
    "candidate"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

### gui.prb_control.items.unit_items.UnitCandidatesSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitCandidatesSortKey"
}

### gui.prb_control.items.unit_items.UnitFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_UnitFlags__flags", 
    "_UnitFlags__flagsDiff", 
    "_UnitFlags__isReady", 
    "isArenaFinished", 
    "isArenaFinishedChanged", 
    "isChanged", 
    "isDevMode", 
    "isExternalLegionariesMatchingChanged", 
    "isExternalLocked", 
    "isExternalLockedStateChanged", 
    "isFinishAssembling", 
    "isFinishAssemblingStateChanged", 
    "isFreezed", 
    "isInArena", 
    "isInArenaChanged", 
    "isInExternalLegionariesMatching", 
    "isInIdle", 
    "isInQueue", 
    "isInQueueChanged", 
    "isInSearch", 
    "isLocked", 
    "isLockedStateChanged", 
    "isOnlyRosterWaitChanged", 
    "isOpened", 
    "isOpenedStateChanged", 
    "isReady", 
    "isSearchStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.unit_items.UnitFlags.isArenaFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isArenaFinishedChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isDevMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isExternalLegionariesMatchingChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isExternalLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isExternalLockedStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isFinishAssembling

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isFinishAssemblingStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isFreezed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isInArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isInArenaChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isInExternalLegionariesMatching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isInIdle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isInQueueChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isLockedStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isOnlyRosterWaitChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isOpenedStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFlags.isSearchStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFlags"
}

### gui.prb_control.items.unit_items.UnitFullData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

UnitStats(unit, flags, stats, playerInfo, slotsIterator)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "flags", 
    "playerInfo", 
    "slotsIterator", 
    "stats", 
    "unit"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.items.unit_items.UnitFullData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFullData"
}

### gui.prb_control.items.unit_items.UnitFullData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new UnitStats object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFullData"
}

### gui.prb_control.items.unit_items.UnitFullData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new UnitStats object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitFullData"
}

### gui.prb_control.items.unit_items.UnitFullData.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitFullData"
}

### gui.prb_control.items.unit_items.UnitFullData.playerInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitFullData"
}

### gui.prb_control.items.unit_items.UnitFullData.slotsIterator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitFullData"
}

### gui.prb_control.items.unit_items.UnitFullData.stats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitFullData"
}

### gui.prb_control.items.unit_items.UnitFullData.unit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitFullData"
}

### gui.prb_control.items.unit_items.UnitRosterSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "TOTAL_SLOTS", 
    "_maxClosedSlots", 
    "_maxEmptySlots", 
    "_maxLegionariesCount", 
    "_maxLevel", 
    "_maxSlots", 
    "_maxTotalLevel", 
    "_minLevel", 
    "_minTotalLevel", 
    "getAllSlotsRange", 
    "getDisabledSlotsRange", 
    "getLegionariesMaxCount", 
    "getLevelsRange", 
    "getMaxClosedSlots", 
    "getMaxEmptySlots", 
    "getMaxLevel", 
    "getMaxSlots", 
    "getMaxTotalLevel", 
    "getMinLevel", 
    "getMinSlots", 
    "getMinTotalLevel", 
    "getPlayersSlotsRange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.unit_items.UnitRosterSettings.getAllSlotsRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

### gui.prb_control.items.unit_items.UnitRosterSettings.getDisabledSlotsRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

### gui.prb_control.items.unit_items.UnitRosterSettings.getLegionariesMaxCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

### gui.prb_control.items.unit_items.UnitRosterSettings.getLevelsRange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

### gui.prb_control.items.unit_items.UnitRosterSettings.getMaxClosedSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

### gui.prb_control.items.unit_items.UnitRosterSettings.getMaxEmptySlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

### gui.prb_control.items.unit_items.UnitRosterSettings.getMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

### gui.prb_control.items.unit_items.UnitRosterSettings.getMaxSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

### gui.prb_control.items.unit_items.UnitRosterSettings.getMaxTotalLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

### gui.prb_control.items.unit_items.UnitRosterSettings.getMinLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

### gui.prb_control.items.unit_items.UnitRosterSettings.getMinSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

### gui.prb_control.items.unit_items.UnitRosterSettings.getMinTotalLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

### gui.prb_control.items.unit_items.UnitRosterSettings.getPlayersSlotsRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitRosterSettings"
}

### gui.prb_control.items.unit_items.UnitStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

UnitStats(readyCount, occupiedSlotsCount, openedSlotsCount, freeSlotsCount, curTotalLevel, levelsSeq)

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "curTotalLevel", 
    "freeSlotsCount", 
    "levelsSeq", 
    "occupiedSlotsCount", 
    "openedSlotsCount", 
    "readyCount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.items.unit_items.UnitStats._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

### gui.prb_control.items.unit_items.UnitStats._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new UnitStats object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

### gui.prb_control.items.unit_items.UnitStats._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new UnitStats object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

### gui.prb_control.items.unit_items.UnitStats.curTotalLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

### gui.prb_control.items.unit_items.UnitStats.freeSlotsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

### gui.prb_control.items.unit_items.UnitStats.levelsSeq

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

### gui.prb_control.items.unit_items.UnitStats.occupiedSlotsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

### gui.prb_control.items.unit_items.UnitStats.openedSlotsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

### gui.prb_control.items.unit_items.UnitStats.readyCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.unit_items.UnitStats"
}

### gui.prb_control.items.unit_items.VehicleInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "getVehicle", 
    "isEmpty", 
    "isReadyToBattle", 
    "itemsCache", 
    "vehClassIdx", 
    "vehInvID", 
    "vehLevel", 
    "vehTypeCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.unit_items.VehicleInfo.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.VehicleInfo"
}

### gui.prb_control.items.unit_items.VehicleInfo.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.VehicleInfo"
}

### gui.prb_control.items.unit_items.VehicleInfo.isReadyToBattle

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_items.VehicleInfo"
}

### gui.prb_control.items.unit_items.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.items.unit_items.getAccountDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.items.unit_items.namedtuple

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

- gui.prb_control.items.unit_items.BadgesHelper — DECLARES_METHOD → gui.prb_control.items.unit_items.BadgesHelper._BadgesHelper__getBadgeExtraInfo (Runtime class dictionary)
- gui.prb_control.items.unit_items.BadgesHelper — DECLARES_METHOD → gui.prb_control.items.unit_items.BadgesHelper._BadgesHelper__getBadgeID (Runtime class dictionary)
- gui.prb_control.items.unit_items.BadgesHelper — DECLARES_METHOD → gui.prb_control.items.unit_items.BadgesHelper._BadgesHelper__getSelectedBadges (Runtime class dictionary)
- gui.prb_control.items.unit_items.BadgesHelper — DECLARES_METHOD → gui.prb_control.items.unit_items.BadgesHelper.getBadge (Runtime class dictionary)
- gui.prb_control.items.unit_items.BadgesHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.DynamicRosterSettings — DECLARES_METHOD → gui.prb_control.items.unit_items.DynamicRosterSettings._extractSettings (Runtime class dictionary)
- gui.prb_control.items.unit_items.DynamicRosterSettings — INHERITS → gui.prb_control.items.unit_items.UnitRosterSettings (Runtime class __bases__)
- gui.prb_control.items.unit_items.IItemsCache — DECLARES_METHOD → gui.prb_control.items.unit_items.IItemsCache.fini (Runtime class dictionary)
- gui.prb_control.items.unit_items.IItemsCache — DECLARES_METHOD → gui.prb_control.items.unit_items.IItemsCache.init (Runtime class dictionary)
- gui.prb_control.items.unit_items.IItemsCache — DECLARES_METHOD → gui.prb_control.items.unit_items.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prb_control.items.unit_items.IItemsCache — DECLARES_METHOD → gui.prb_control.items.unit_items.IItemsCache.update (Runtime class dictionary)
- gui.prb_control.items.unit_items.IItemsCache — DECLARES_PROPERTY → gui.prb_control.items.unit_items.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prb_control.items.unit_items.IItemsCache — DECLARES_PROPERTY → gui.prb_control.items.unit_items.IItemsCache.items (Runtime property descriptor)
- gui.prb_control.items.unit_items.IItemsCache — DECLARES_PROPERTY → gui.prb_control.items.unit_items.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.items.unit_items.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_METHOD → gui.prb_control.items.unit_items.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_PROPERTY → gui.prb_control.items.unit_items.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.items.unit_items.ILobbyContext — DECLARES_PROPERTY → gui.prb_control.items.unit_items.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.items.unit_items.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.getAvailableSlots (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.getBadge (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.getExtraData (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.getFullName (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.getRegion (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.getSlotsToVehicles (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.getTimeJoin (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.getVehiclesCDs (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.getVehiclesToSlot (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.getVehiclesToSlots (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.isCommander (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.isCurrentPlayer (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.isFinishAssembling (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.isInArena (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.isInQueue (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.isInSearch (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.isInvite (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.isLegionary (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.PlayerUnitInfo.isOffline (Runtime class dictionary)
- gui.prb_control.items.unit_items.PlayerUnitInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.PredefinedRosterSettings — INHERITS → gui.prb_control.items.unit_items.UnitRosterSettings (Runtime class __bases__)
- gui.prb_control.items.unit_items.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.items.unit_items.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.items.unit_items.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.items.unit_items.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.items.unit_items.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.items.unit_items.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.items.unit_items.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.items.unit_items.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.prb_control.items.unit_items.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.ReprInjector — DECLARES_METHOD → gui.prb_control.items.unit_items.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.items.unit_items.ReprInjector — DECLARES_METHOD → gui.prb_control.items.unit_items.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.items.unit_items.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.SlotInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.SlotState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.prb_control.items.unit_items.SortKey — DECLARES_METHOD → gui.prb_control.items.unit_items.SortKey._cmp (Runtime class dictionary)
- gui.prb_control.items.unit_items.SortKey — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.SupportedRosterSettings — DECLARES_METHOD → gui.prb_control.items.unit_items.SupportedRosterSettings.last (Runtime class dictionary)
- gui.prb_control.items.unit_items.SupportedRosterSettings — DECLARES_METHOD → gui.prb_control.items.unit_items.SupportedRosterSettings.list (Runtime class dictionary)
- gui.prb_control.items.unit_items.SupportedRosterSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.UnitCandidatesSortKey — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitCandidatesSortKey._cmp (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitCandidatesSortKey — INHERITS → gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isArenaFinished (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isArenaFinishedChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isDevMode (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isExternalLegionariesMatchingChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isExternalLocked (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isExternalLockedStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isFinishAssembling (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isFinishAssemblingStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isFreezed (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isInArena (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isInArenaChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isInExternalLegionariesMatching (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isInIdle (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isInQueue (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isInQueueChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isInSearch (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isLocked (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isLockedStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isOnlyRosterWaitChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isOpened (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isOpenedStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isReady (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFlags.isSearchStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.UnitFullData — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFullData._asdict (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFullData — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFullData._make (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFullData — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitFullData._replace (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitFullData — DECLARES_PROPERTY → gui.prb_control.items.unit_items.UnitFullData.flags (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitFullData — DECLARES_PROPERTY → gui.prb_control.items.unit_items.UnitFullData.playerInfo (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitFullData — DECLARES_PROPERTY → gui.prb_control.items.unit_items.UnitFullData.slotsIterator (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitFullData — DECLARES_PROPERTY → gui.prb_control.items.unit_items.UnitFullData.stats (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitFullData — DECLARES_PROPERTY → gui.prb_control.items.unit_items.UnitFullData.unit (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitFullData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.items.unit_items.UnitRosterSettings — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitRosterSettings.getAllSlotsRange (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitRosterSettings.getDisabledSlotsRange (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitRosterSettings.getLegionariesMaxCount (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitRosterSettings.getLevelsRange (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitRosterSettings.getMaxClosedSlots (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitRosterSettings.getMaxEmptySlots (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitRosterSettings.getMaxLevel (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitRosterSettings.getMaxSlots (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitRosterSettings.getMaxTotalLevel (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitRosterSettings.getMinLevel (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitRosterSettings.getMinSlots (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitRosterSettings.getMinTotalLevel (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitRosterSettings.getPlayersSlotsRange (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitRosterSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items.UnitStats — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitStats._asdict (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitStats — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitStats._make (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitStats — DECLARES_METHOD → gui.prb_control.items.unit_items.UnitStats._replace (Runtime class dictionary)
- gui.prb_control.items.unit_items.UnitStats — DECLARES_PROPERTY → gui.prb_control.items.unit_items.UnitStats.curTotalLevel (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitStats — DECLARES_PROPERTY → gui.prb_control.items.unit_items.UnitStats.freeSlotsCount (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitStats — DECLARES_PROPERTY → gui.prb_control.items.unit_items.UnitStats.levelsSeq (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitStats — DECLARES_PROPERTY → gui.prb_control.items.unit_items.UnitStats.occupiedSlotsCount (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitStats — DECLARES_PROPERTY → gui.prb_control.items.unit_items.UnitStats.openedSlotsCount (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitStats — DECLARES_PROPERTY → gui.prb_control.items.unit_items.UnitStats.readyCount (Runtime property descriptor)
- gui.prb_control.items.unit_items.UnitStats — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.items.unit_items.VehicleInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.VehicleInfo.getVehicle (Runtime class dictionary)
- gui.prb_control.items.unit_items.VehicleInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.VehicleInfo.isEmpty (Runtime class dictionary)
- gui.prb_control.items.unit_items.VehicleInfo — DECLARES_METHOD → gui.prb_control.items.unit_items.VehicleInfo.isReadyToBattle (Runtime class dictionary)
- gui.prb_control.items.unit_items.VehicleInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_items — IMPORTS → copy (Runtime module namespace reference)
- gui.prb_control.items.unit_items — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.prb_control.items.unit_items — IMPORTS → itertools (Runtime module namespace reference)
- gui.prb_control.items.unit_items — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:03Z | runtime_introspection | Read-only REPL inventory: 166 symbols and 158 relationships.
