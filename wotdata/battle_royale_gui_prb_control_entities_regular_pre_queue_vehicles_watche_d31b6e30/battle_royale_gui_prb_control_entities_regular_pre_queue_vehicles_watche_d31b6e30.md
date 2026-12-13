# battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher runtime API

- Module: battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:09Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseVehiclesWatcher", 
    "BattleRoyaleVehiclesWatcher", 
    "IItemsCache", 
    "ILobbyContext", 
    "REQ_CRITERIA", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "dependency", 
    "viewvalues"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_BaseVehiclesWatcher__compareVehStateByPriority", 
    "_BaseVehiclesWatcher__itemsCache", 
    "_BaseVehiclesWatcher__setCustomStates", 
    "_VEH_STATE_PRIORITIES", 
    "_clearCustomsStates", 
    "_getUnsuitableVehicles", 
    "_getUnsuitableVehiclesBase", 
    "_getVehiclesCustomStates", 
    "_update", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority

- Kind: method
- Signature: (self, oldState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher._clearCustomsStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehiclesBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getVehiclesCustomStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher._update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BattleRoyaleVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getUnsuitableVehicles", 
    "itemsCache", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BattleRoyaleVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BattleRoyaleVehiclesWatcher"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.viewvalues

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

- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher._clearCustomsStates (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehiclesBase (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getVehiclesCustomStates (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher._update (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher.start (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher.stop (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BaseVehiclesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BattleRoyaleVehiclesWatcher — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BattleRoyaleVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.BattleRoyaleVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache.onDisconnected (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache.update (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache.items (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.clear (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getBattlesCount (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getCredentials (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getGuiCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getPeripheryName (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getRegionCode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.getServerSettings (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.isAccountComplete (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.setAccountComplete (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.setCredentials (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.setServerSettings (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.update (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.collectUiStats (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.vehicles_watcher — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:09Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 63 relationships.
