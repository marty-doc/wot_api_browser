# gui.prb_control.entities.ranked.pre_queue.vehicles_watcher runtime API

- Module: gui.prb_control.entities.ranked.pre_queue.vehicles_watcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:57Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "IItemsCache", 
    "ILobbyContext", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "REQ_CRITERIA", 
    "RankedVehiclesWatcher", 
    "RestrictedVehiclesWatcher", 
    "chain", 
    "dependency", 
    "server_settings", 
    "typing"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache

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

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext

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

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA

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

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_RankedVehiclesWatcher__itemsCache", 
    "_RankedVehiclesWatcher__lobbyContext", 
    "_RankedVehiclesWatcher__onServerSettingsChanged", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher._RankedVehiclesWatcher__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher._getForbiddenVehicleClasses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher._getForbiddenVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_RestrictedVehiclesWatcher__itemsCache", 
    "_getAllowedVehicleTypes", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getAllowedVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleClasses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

### gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache.fini (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache.init (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache.update (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache.items (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_PROPERTY → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_PROPERTY → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher._RankedVehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher.start (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RankedVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher — IMPORTS → helpers.server_settings (Runtime module namespace reference)
- gui.prb_control.entities.ranked.pre_queue.vehicles_watcher — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:57Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 67 relationships.
