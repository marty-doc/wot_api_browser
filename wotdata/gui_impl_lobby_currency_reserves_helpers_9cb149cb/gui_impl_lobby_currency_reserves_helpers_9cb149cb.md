# gui.impl.lobby.currency_reserves.helpers runtime API

- Module: gui.impl.lobby.currency_reserves.helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:57:28Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### gui.impl.lobby.currency_reserves.helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "AccountCommands", 
    "BigWorld", 
    "CREDITS_VALUE_KEY", 
    "FREE_XP_VALUE_KEY", 
    "GOLD_VALUE_KEY", 
    "IItemsCache", 
    "ILobbyContext", 
    "PiggyBankConstants", 
    "REQ_CRITERIA", 
    "_getCurrentReserves", 
    "_logger", 
    "_onCmdResponseReceived", 
    "absolute_import", 
    "dependency", 
    "getDeltaTimeHelper", 
    "getFreeXpEarningVehicles", 
    "getOpenTimeHelper", 
    "isFreeXpReserveLimitReached", 
    "logging", 
    "setCreditsReserveDev", 
    "setFreeXPReserveDev", 
    "setGoldReserveDev", 
    "setReservesPiggyBankDev", 
    "smashPiggyBankDev", 
    "time_utils"
  ]
}

### gui.impl.lobby.currency_reserves.helpers.CREDITS_VALUE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.currency_reserves.helpers.FREE_XP_VALUE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.currency_reserves.helpers.GOLD_VALUE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.currency_reserves.helpers.IItemsCache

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

### gui.impl.lobby.currency_reserves.helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.IItemsCache"
}

### gui.impl.lobby.currency_reserves.helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.IItemsCache"
}

### gui.impl.lobby.currency_reserves.helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.IItemsCache"
}

### gui.impl.lobby.currency_reserves.helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.IItemsCache"
}

### gui.impl.lobby.currency_reserves.helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.IItemsCache"
}

### gui.impl.lobby.currency_reserves.helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.IItemsCache"
}

### gui.impl.lobby.currency_reserves.helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.IItemsCache"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext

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

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

### gui.impl.lobby.currency_reserves.helpers.PiggyBankConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FREE_XP_MAX_AMOUNT", 
    "MAX_AMOUNT", 
    "OPEN_SOON_THRESHOLD_DEFAULT", 
    "PIGGY_BANK", 
    "SMASH_MAX_DELAY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA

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

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

### gui.impl.lobby.currency_reserves.helpers._getCurrentReserves

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.currency_reserves.helpers._logger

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

### gui.impl.lobby.currency_reserves.helpers._onCmdResponseReceived

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.currency_reserves.helpers.getDeltaTimeHelper

- Kind: function
- Signature: (config, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.currency_reserves.helpers.getFreeXpEarningVehicles

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.currency_reserves.helpers.getOpenTimeHelper

- Kind: function
- Signature: (config, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.currency_reserves.helpers.isFreeXpReserveLimitReached

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.currency_reserves.helpers.setCreditsReserveDev

- Kind: function
- Signature: (creditsVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.currency_reserves.helpers.setFreeXPReserveDev

- Kind: function
- Signature: (freeXPVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.currency_reserves.helpers.setGoldReserveDev

- Kind: function
- Signature: (goldVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.currency_reserves.helpers.setReservesPiggyBankDev

- Kind: function
- Signature: (creditsVal, goldVal, freeXPVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.currency_reserves.helpers.smashPiggyBankDev

- Kind: function
- Signature: ()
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

- gui.impl.lobby.currency_reserves.helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.helpers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.helpers.PiggyBankConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.currency_reserves.helpers — IMPORTS → AccountCommands (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.helpers — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.helpers — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.helpers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:57:28Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 57 relationships.
