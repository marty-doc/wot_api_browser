# account_helpers.telecom_rentals runtime API

- Module: account_helpers.telecom_rentals
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:47Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### account_helpers.telecom_rentals

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "AccountCommands", 
    "AccountSyncData", 
    "Event", 
    "IItemsCache", 
    "ILobbyContext", 
    "PARTNERSHIP_BLOCKED_TOKEN_NAME", 
    "PARTNERSHIP_TOKEN_NAME", 
    "PartnershipState", 
    "REQ_CRITERIA", 
    "ROSTER_EXPIRATION_TOKEN_NAME", 
    "TelecomRentals", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "settings", 
    "typing"
  ]
}

### account_helpers.telecom_rentals.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### account_helpers.telecom_rentals.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.Event"
}

### account_helpers.telecom_rentals.IItemsCache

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

### account_helpers.telecom_rentals.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.telecom_rentals.IItemsCache"
}

### account_helpers.telecom_rentals.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.IItemsCache"
}

### account_helpers.telecom_rentals.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.IItemsCache"
}

### account_helpers.telecom_rentals.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.telecom_rentals.IItemsCache"
}

### account_helpers.telecom_rentals.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.IItemsCache"
}

### account_helpers.telecom_rentals.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.IItemsCache"
}

### account_helpers.telecom_rentals.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.telecom_rentals.IItemsCache"
}

### account_helpers.telecom_rentals.ILobbyContext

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

### account_helpers.telecom_rentals.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

### account_helpers.telecom_rentals.PARTNERSHIP_BLOCKED_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### account_helpers.telecom_rentals.PARTNERSHIP_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### account_helpers.telecom_rentals.PartnershipState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVE_PARTNERSHIP", 
    "BLOCKED_PARTNERSHIP", 
    "NO_PARTNERSHIP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### account_helpers.telecom_rentals.REQ_CRITERIA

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

### account_helpers.telecom_rentals.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.ROSTER_EXPIRATION_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### account_helpers.telecom_rentals.TelecomRentals

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_lobbyContext", 
    "_onCmdResponseReceived", 
    "getAvailableRentCount", 
    "getRentsPending", 
    "getRosterExpirationTime", 
    "getTotalRentCount", 
    "hasPartnership", 
    "isActive", 
    "isBlocked", 
    "itemsCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetRentsPending", 
    "setAccount", 
    "setRentPending", 
    "setRentalTokensDev", 
    "simulateRentTank", 
    "synchronize", 
    "togglePartnership"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.telecom_rentals.TelecomRentals._onCmdResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.getAvailableRentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.getRentsPending

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.getRosterExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.getTotalRentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.hasPartnership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.isBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.resetRentsPending

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.setRentPending

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.setRentalTokensDev

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.simulateRentTank

- Kind: method
- Signature: (self, tankId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.togglePartnership

- Kind: method
- Signature: (self, partnershipState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.telecom_rentals.Event — DECLARES_METHOD → account_helpers.telecom_rentals.Event.clear (Runtime class dictionary)
- account_helpers.telecom_rentals.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- account_helpers.telecom_rentals.IItemsCache — DECLARES_METHOD → account_helpers.telecom_rentals.IItemsCache.fini (Runtime class dictionary)
- account_helpers.telecom_rentals.IItemsCache — DECLARES_METHOD → account_helpers.telecom_rentals.IItemsCache.init (Runtime class dictionary)
- account_helpers.telecom_rentals.IItemsCache — DECLARES_METHOD → account_helpers.telecom_rentals.IItemsCache.onDisconnected (Runtime class dictionary)
- account_helpers.telecom_rentals.IItemsCache — DECLARES_METHOD → account_helpers.telecom_rentals.IItemsCache.update (Runtime class dictionary)
- account_helpers.telecom_rentals.IItemsCache — DECLARES_PROPERTY → account_helpers.telecom_rentals.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- account_helpers.telecom_rentals.IItemsCache — DECLARES_PROPERTY → account_helpers.telecom_rentals.IItemsCache.items (Runtime property descriptor)
- account_helpers.telecom_rentals.IItemsCache — DECLARES_PROPERTY → account_helpers.telecom_rentals.IItemsCache.waitForSync (Runtime property descriptor)
- account_helpers.telecom_rentals.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.clear (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.getBattlesCount (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.getCredentials (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.getGuiCtx (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.getPeripheryName (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.getRegionCode (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.getServerSettings (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.isAccountComplete (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.setAccountComplete (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.setCredentials (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.setServerSettings (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.update (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_METHOD → account_helpers.telecom_rentals.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_PROPERTY → account_helpers.telecom_rentals.ILobbyContext.collectUiStats (Runtime property descriptor)
- account_helpers.telecom_rentals.ILobbyContext — DECLARES_PROPERTY → account_helpers.telecom_rentals.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- account_helpers.telecom_rentals.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.telecom_rentals.PartnershipState — INHERITS → enum.IntEnum (Runtime class __bases__)
- account_helpers.telecom_rentals.REQ_CRITERIA — DECLARES_METHOD → account_helpers.telecom_rentals.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA — DECLARES_METHOD → account_helpers.telecom_rentals.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA — DECLARES_METHOD → account_helpers.telecom_rentals.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA — DECLARES_METHOD → account_helpers.telecom_rentals.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA — DECLARES_METHOD → account_helpers.telecom_rentals.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA — DECLARES_METHOD → account_helpers.telecom_rentals.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA — DECLARES_METHOD → account_helpers.telecom_rentals.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals._onCmdResponseReceived (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals.getAvailableRentCount (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals.getRentsPending (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals.getRosterExpirationTime (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals.getTotalRentCount (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals.hasPartnership (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals.isActive (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals.isBlocked (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals.resetRentsPending (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals.setAccount (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals.setRentPending (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals.setRentalTokensDev (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals.simulateRentTank (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals.synchronize (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — DECLARES_METHOD → account_helpers.telecom_rentals.TelecomRentals.togglePartnership (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.telecom_rentals — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.telecom_rentals — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.telecom_rentals — IMPORTS → account_helpers.AccountSyncData (Runtime module namespace reference)
- account_helpers.telecom_rentals — IMPORTS → gui.server_events.settings (Runtime module namespace reference)
- account_helpers.telecom_rentals — IMPORTS → helpers.dependency (Runtime module namespace reference)
- account_helpers.telecom_rentals — IMPORTS → logging (Runtime module namespace reference)
- account_helpers.telecom_rentals — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:09Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 78 relationships.
