# gui.shared.utils.requesters.tokens_requester runtime API

- Module: gui.shared.utils.requesters.tokens_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:48Z
- Symbols: 148
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.tokens_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BaseDelta", 
    "BigWorld", 
    "IGuiItemsFactory", 
    "ILobbyContext", 
    "ITokensRequester", 
    "LOOTBOX_TOKEN_PREFIX", 
    "QUEST_DELTAS_TOKENS_PROGRESS", 
    "QuestDeltasSettings", 
    "TOTAL_KEY", 
    "Token", 
    "TokensProgressDelta", 
    "TokensRequester", 
    "_logger", 
    "absolute_import", 
    "await_callback", 
    "dependency", 
    "functools", 
    "iteritems", 
    "logging", 
    "time", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "wg_async"
  ]
}

### gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

### gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.tokens_requester.BaseDelta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_getDataIterator", 
    "_getDefaultValue", 
    "_hasEntryChanged", 
    "_initializePrevValues", 
    "_removeOutdatedValues", 
    "clear", 
    "eventsCache", 
    "getPrevValue", 
    "hasDiff", 
    "update", 
    "updatePrevValueToCurrentValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.tokens_requester.BaseDelta._getDataIterator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

### gui.shared.utils.requesters.tokens_requester.BaseDelta._getDefaultValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

### gui.shared.utils.requesters.tokens_requester.BaseDelta._hasEntryChanged

- Kind: method
- Signature: (self, entryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

### gui.shared.utils.requesters.tokens_requester.BaseDelta._initializePrevValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

### gui.shared.utils.requesters.tokens_requester.BaseDelta._removeOutdatedValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

### gui.shared.utils.requesters.tokens_requester.BaseDelta.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

### gui.shared.utils.requesters.tokens_requester.BaseDelta.getPrevValue

- Kind: method
- Signature: (self, entryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

### gui.shared.utils.requesters.tokens_requester.BaseDelta.hasDiff

- Kind: method
- Signature: (self, entryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

### gui.shared.utils.requesters.tokens_requester.BaseDelta.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

### gui.shared.utils.requesters.tokens_requester.BaseDelta.updatePrevValueToCurrentValue

- Kind: method
- Signature: (self, entryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext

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

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "getAttemptsAfterGuaranteedRewards", 
    "getFreeLootBoxes", 
    "getLastViewedProgress", 
    "getLootBoxByID", 
    "getLootBoxByTokenID", 
    "getLootBoxRerollHistory", 
    "getLootBoxes", 
    "getLootBoxesCountByType", 
    "getLootBoxesStats", 
    "getRerollState", 
    "getToken", 
    "getTokenCount", 
    "getTokenExpiryTime", 
    "getTokenInfo", 
    "getTokens", 
    "getTokensByPrefixAndPostfix", 
    "hasTokenCountChanged", 
    "isTokenAvailable", 
    "markTokenProgressAsViewed", 
    "onDisconnected"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getAttemptsAfterGuaranteedRewards

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getFreeLootBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLastViewedProgress

- Kind: method
- Signature: (self, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxByID

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxByTokenID

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxRerollHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxesCountByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getRerollState

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getToken

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokenCount

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokenExpiryTime

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokenInfo

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokensByPrefixAndPostfix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.hasTokenCountChanged

- Kind: method
- Signature: (self, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.isTokenAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.markTokenProgressAsViewed

- Kind: method
- Signature: (self, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.LOOTBOX_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.shared.utils.requesters.tokens_requester.QUEST_DELTAS_TOKENS_PROGRESS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.shared.utils.requesters.tokens_requester.QuestDeltasSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_saveToSettings"
  ], 
  "bases": [
    "UserDict.IterableUserDict"
  ]
}

### gui.shared.utils.requesters.tokens_requester.QuestDeltasSettings._saveToSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.QuestDeltasSettings"
}

### gui.shared.utils.requesters.tokens_requester.TOTAL_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.utils.requesters.tokens_requester.Token

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Token(expireTime, count)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "expireTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.tokens_requester.Token._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.Token"
}

### gui.shared.utils.requesters.tokens_requester.Token._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Token object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.Token"
}

### gui.shared.utils.requesters.tokens_requester.Token._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Token object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.Token"
}

### gui.shared.utils.requesters.tokens_requester.Token.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.tokens_requester.Token"
}

### gui.shared.utils.requesters.tokens_requester.Token.expireTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.tokens_requester.Token"
}

### gui.shared.utils.requesters.tokens_requester.TokensProgressDelta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDataIterator", 
    "_getDefaultValue"
  ], 
  "bases": [
    "gui.shared.utils.requesters.common.BaseDelta"
  ]
}

### gui.shared.utils.requesters.tokens_requester.TokensProgressDelta._getDataIterator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensProgressDelta"
}

### gui.shared.utils.requesters.tokens_requester.TokensProgressDelta._getDefaultValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensProgressDelta"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_TokensRequester__clearLootBoxes", 
    "_TokensRequester__createLootBoxes", 
    "_TokensRequester__requestTokensCache", 
    "_TokensRequester__updateLootBoxes", 
    "_preprocessValidData", 
    "_requestCache", 
    "clear", 
    "getAttemptsAfterGuaranteedRewards", 
    "getAttemptsAfterRewardsWithBonusProbability", 
    "getFreeLootBoxes", 
    "getLastViewedProgress", 
    "getLootBoxByID", 
    "getLootBoxByTokenID", 
    "getLootBoxRerollHistory", 
    "getLootBoxes", 
    "getLootBoxesCountByType", 
    "getLootBoxesStats", 
    "getRerollState", 
    "getToken", 
    "getTokenCount", 
    "getTokenExpiryTime", 
    "getTokenInfo", 
    "getTokens", 
    "getTokensByPrefixAndPostfix", 
    "hasTokenCountChanged", 
    "isTokenAvailable", 
    "itemsFactory", 
    "lobbyContext", 
    "markTokenProgressAsViewed", 
    "onDisconnected", 
    "updateAllLootBoxes"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.ITokensRequester"
  ]
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester._TokensRequester__clearLootBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester._TokensRequester__createLootBoxes

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester._TokensRequester__requestTokensCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester._TokensRequester__updateLootBoxes

- Kind: method
- Signature: (self, tokensCache, rerollHistory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester._requestCache

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getAttemptsAfterGuaranteedRewards

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getAttemptsAfterRewardsWithBonusProbability

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getFreeLootBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getLastViewedProgress

- Kind: method
- Signature: (self, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxByID

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxByTokenID

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxRerollHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxesCountByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getRerollState

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getToken

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokenCount

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokenExpiryTime

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokenInfo

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokensByPrefixAndPostfix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.hasTokenCountChanged

- Kind: method
- Signature: (self, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.isTokenAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.markTokenProgressAsViewed

- Kind: method
- Signature: (self, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester.TokensRequester.updateAllLootBoxes

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

### gui.shared.utils.requesters.tokens_requester._logger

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

### gui.shared.utils.requesters.tokens_requester.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.tokens_requester.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.tokens_requester.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.tokens_requester.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.tokens_requester.wg_async

- Kind: function
- Signature: (func)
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

- gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.BaseDelta._getDataIterator (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.BaseDelta._getDefaultValue (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.BaseDelta._hasEntryChanged (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.BaseDelta._initializePrevValues (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.BaseDelta._removeOutdatedValues (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.BaseDelta.clear (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.BaseDelta.getPrevValue (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.BaseDelta.hasDiff (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.BaseDelta.update (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.BaseDelta.updatePrevValueToCurrentValue (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.update (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_PROPERTY → gui.shared.utils.requesters.tokens_requester.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — DECLARES_PROPERTY → gui.shared.utils.requesters.tokens_requester.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.getAttemptsAfterGuaranteedRewards (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.getFreeLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLastViewedProgress (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxByID (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxByTokenID (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxRerollHistory (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxesCountByType (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxesStats (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.getRerollState (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.getToken (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokenCount (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokenExpiryTime (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokenInfo (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokens (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokensByPrefixAndPostfix (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.hasTokenCountChanged (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.isTokenAvailable (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.markTokenProgressAsViewed (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.ITokensRequester.onDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.QuestDeltasSettings — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.QuestDeltasSettings._saveToSettings (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.QuestDeltasSettings — INHERITS → UserDict.IterableUserDict (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.TokensProgressDelta — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensProgressDelta._getDataIterator (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensProgressDelta — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensProgressDelta._getDefaultValue (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensProgressDelta — INHERITS → gui.shared.utils.requesters.common.BaseDelta (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester._TokensRequester__clearLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester._TokensRequester__createLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester._TokensRequester__requestTokensCache (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester._TokensRequester__updateLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getAttemptsAfterGuaranteedRewards (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getAttemptsAfterRewardsWithBonusProbability (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getFreeLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getLastViewedProgress (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxByID (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxByTokenID (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxRerollHistory (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxesCountByType (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxesStats (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getRerollState (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getToken (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokenCount (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokenExpiryTime (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokenInfo (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokens (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokensByPrefixAndPostfix (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.hasTokenCountChanged (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.isTokenAvailable (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.markTokenProgressAsViewed (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.onDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.TokensRequester.updateAllLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.TokensRequester — INHERITS → skeletons.gui.shared.utils.requesters.ITokensRequester (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.Token — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.Token._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.Token — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.Token._make (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.Token — DECLARES_METHOD → gui.shared.utils.requesters.tokens_requester.Token._replace (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.Token — DECLARES_PROPERTY → gui.shared.utils.requesters.tokens_requester.Token.count (Runtime property descriptor)
- gui.shared.utils.requesters.tokens_requester.Token — DECLARES_PROPERTY → gui.shared.utils.requesters.tokens_requester.Token.expireTime (Runtime property descriptor)
- gui.shared.utils.requesters.tokens_requester.Token — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.requesters.tokens_requester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.tokens_requester — IMPORTS → functools (Runtime module namespace reference)
- gui.shared.utils.requesters.tokens_requester — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.requesters.tokens_requester — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.utils.requesters.tokens_requester — IMPORTS → time (Runtime module namespace reference)
- gui.shared.utils.requesters.tokens_requester — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:48Z | runtime_introspection | Read-only REPL inventory: 148 symbols and 146 relationships.
