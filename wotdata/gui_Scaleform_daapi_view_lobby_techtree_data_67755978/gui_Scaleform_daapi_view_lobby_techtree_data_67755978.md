# gui.Scaleform.daapi.view.lobby.techtree.data runtime API

- Module: gui.Scaleform.daapi.view.lobby.techtree.data
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:03Z
- Symbols: 259
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.techtree.data

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "DEFAULT_UNLOCK_PROPS", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "ITEM_TYPE_NAMES", 
    "ITradeInController", 
    "LUI_RULES", 
    "MAX_PATH_LIMIT", 
    "ModuleDependencies", 
    "NODE_STATE", 
    "NODE_STATE_FLAGS", 
    "NationTreeData", 
    "REQ_CRITERIA", 
    "RESEARCH_ITEMS", 
    "ResearchItemsData", 
    "SelectedNation", 
    "SoftException", 
    "UnlockProps", 
    "UnlockStats", 
    "_BaseDumper", 
    "_ItemsData", 
    "_checkCollectibleEnabled", 
    "_logger", 
    "absolute_import", 
    "canBuyGoldForItemThroughWeb", 
    "chain", 
    "choice", 
    "dependency", 
    "g_currentVehicle", 
    "g_techTreeDP", 
    "getInstalledModulesCDs", 
    "getTypeOfCD", 
    "lfilter", 
    "lmap", 
    "logging", 
    "nodes", 
    "prbDispatcherProperty", 
    "typing", 
    "vehicles_core", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.DEFAULT_UNLOCK_PROPS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "parentID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "unlockIdx", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "xpCost", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "required", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "discount", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "xpFullCost", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "addTradeInPriceIfNeeded", 
    "getAllPossibleVehiclesToBuy", 
    "getAllPossibleVehiclesToSell", 
    "getConfig", 
    "getExpirationTime", 
    "getPossibleVehiclesToBuy", 
    "getSelectedVehicleToBuy", 
    "getSelectedVehicleToSell", 
    "getTradeInDiscounts", 
    "getTradeInPrice", 
    "getVehiclesToBuy", 
    "getVehiclesToSell", 
    "hasAvailableOffer", 
    "isEnabled", 
    "selectVehicleToBuy", 
    "selectVehicleToSell", 
    "validatePossibleVehicleToBuy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.addTradeInPriceIfNeeded

- Kind: method
- Signature: (self, vehicle, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getAllPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getAllPossibleVehiclesToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getSelectedVehicleToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getSelectedVehicleToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getTradeInDiscounts

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getTradeInPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getVehiclesToBuy

- Kind: method
- Signature: (self, respectSelectedVehicleToSell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getVehiclesToSell

- Kind: method
- Signature: (self, respectSelectedVehicleToBuy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.hasAvailableOffer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.selectVehicleToBuy

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.selectVehicleToSell

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.validatePossibleVehicleToBuy

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.MAX_PATH_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ModuleDependencies__addConflicted", 
    "_ModuleDependencies__conflictedModulesCD", 
    "_ModuleDependencies__getSuitableModulesForGun", 
    "_ModuleDependencies__hasConflicted", 
    "_ModuleDependencies__initConflictedList", 
    "_ModuleDependencies__stockModules", 
    "_getModule", 
    "_installModule", 
    "clearConflictedModules", 
    "dispose", 
    "getConflictedModules", 
    "getSuitableChassis", 
    "hasConflicted", 
    "updateConflicted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._ModuleDependencies__addConflicted

- Kind: method
- Signature: (self, moduleTypeID, moduleCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._ModuleDependencies__getSuitableModulesForGun

- Kind: method
- Signature: (self, gunIntCD, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._ModuleDependencies__initConflictedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._getModule

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._installModule

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.clearConflictedModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.getConflictedModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.getSuitableChassis

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.hasConflicted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.updateConflicted

- Kind: method
- Signature: (self, moduleId, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "canTradeIn", 
    "canTradeOff", 
    "change2Unlocked", 
    "changeLast2Buy", 
    "hasBlueprints", 
    "inInventory", 
    "isActionVehicle", 
    "isAnnouncement", 
    "isAvailable2Buy", 
    "isAvailable2Sell", 
    "isAvailable2Unlock", 
    "isBuyForCredits", 
    "isBuyForGold", 
    "isCollectible", 
    "isCollectibleActionVehicle", 
    "isInstalled", 
    "isNext2Unlock", 
    "isPremium", 
    "isRentAvailable", 
    "isRentalOver", 
    "isRestoreAvailable", 
    "isUnlocked", 
    "isVehicleCanBeChanged", 
    "isWasInBattle", 
    "printStates", 
    "remove", 
    "removeIfHas", 
    "setNext2Unlock"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.add

- Kind: method
- Signature: (cls, state, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.addIfNot

- Kind: method
- Signature: (cls, state, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.canTradeIn

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.canTradeOff

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.change2Unlocked

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.changeLast2Buy

- Kind: method
- Signature: (cls, state, isLast2Buy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.hasBlueprints

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.inInventory

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isActionVehicle

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isAnnouncement

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isAvailable2Buy

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isAvailable2Sell

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isAvailable2Unlock

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isBuyForCredits

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isBuyForGold

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isCollectible

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isCollectibleActionVehicle

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isInstalled

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isNext2Unlock

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isPremium

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isRentAvailable

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isRentalOver

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isRestoreAvailable

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isUnlocked

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isVehicleCanBeChanged

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isWasInBattle

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.printStates

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.remove

- Kind: method
- Signature: (cls, state, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.removeIfHas

- Kind: method
- Signature: (cls, state, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.setNext2Unlock

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "ACTION", 
    "ANNOUNCEMENT", 
    "AUTO_UNLOCKED", 
    "BLUEPRINT", 
    "CAN_SELL", 
    "CAN_TRADE_IN", 
    "CAN_TRADE_OFF", 
    "COLLECTIBLE", 
    "COLLECTIBLE_ACTION", 
    "DASHED", 
    "ELITE", 
    "ENOUGH_MONEY", 
    "ENOUGH_XP", 
    "HAS_TECH_TREE_EVENT", 
    "INSTALLED", 
    "IN_INVENTORY", 
    "LAST_2_BUY", 
    "LOCKED", 
    "NEXT_2_UNLOCK", 
    "NOT_CLICKABLE", 
    "PREMIUM", 
    "PURCHASE_DISABLED", 
    "RENT_AVAILABLE", 
    "RESTORE_AVAILABLE", 
    "SELECTED", 
    "TECH_TREE_EVENT_DISCOUNT_ONLY", 
    "UNLOCKED", 
    "VEHICLE_CAN_BE_CHANGED", 
    "VEHICLE_IN_RENT", 
    "VEHICLE_RENTAL_IS_OVER", 
    "WAS_IN_BATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_NationTreeData__isInInventory", 
    "_canSell", 
    "_change2Unlocked", 
    "_change2UnlockedByCD", 
    "_changeNext2Unlock", 
    "_changePreviouslyUnlockedByCD", 
    "_findActionNode", 
    "_findSelectedNode", 
    "_makeAnnouncementNode", 
    "_makeRealExposedNode", 
    "_needLast2BuyFlag", 
    "clear", 
    "getRootItem", 
    "invalidateUnlocks", 
    "invalidateXpCosts", 
    "load"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._NationTreeData__isInInventory

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._canSell

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._change2Unlocked

- Kind: method
- Signature: (self, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._change2UnlockedByCD

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._changeNext2Unlock

- Kind: method
- Signature: (self, nodeCD, unlockProps, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._changePreviouslyUnlockedByCD

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._findActionNode

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._findSelectedNode

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._makeAnnouncementNode

- Kind: method
- Signature: (node, displayInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._makeRealExposedNode

- Kind: method
- Signature: (self, node, guiItem, unlockStats, displayInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._needLast2BuyFlag

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.getRootItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.invalidateUnlocks

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.invalidateXpCosts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_ResearchItemsData__fixLevel", 
    "_ResearchItemsData__fixPath", 
    "_addTopNode", 
    "_canSell", 
    "_findNext2UnlockItems", 
    "_getAnnouncementData", 
    "_getNewCost", 
    "_getNodeData", 
    "_getNodesToInvalidate", 
    "_getRootUnlocksDescrs", 
    "_itemsCache", 
    "_loadAnnouncement", 
    "_loadAutoUnlockItems", 
    "_loadItems", 
    "_loadRoot", 
    "_loadTopLevel", 
    "_mayObtainForMoney", 
    "_moduleInstaller", 
    "_needLast2BuyFlag", 
    "_rootCD", 
    "_setModuleInstaller", 
    "clear", 
    "clearRootCD", 
    "getNationID", 
    "getRootCD", 
    "getRootItem", 
    "getRootNode", 
    "getTopLevel", 
    "getTopLevelByItemCD", 
    "getUrgentIds", 
    "invalidateHovered", 
    "invalidateInstalled", 
    "invalidateItem", 
    "invalidateUnlocks", 
    "invalidateVehicleCollectorState", 
    "isInstallItemsEnabled", 
    "isRedrawNodes", 
    "load", 
    "setRootCD"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._ResearchItemsData__fixLevel

- Kind: method
- Signature: (self, itemTypeID, path, maxPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._ResearchItemsData__fixPath

- Kind: method
- Signature: (self, itemTypeID, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._addTopNode

- Kind: method
- Signature: (self, nodeCD, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._canSell

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._findNext2UnlockItems

- Kind: method
- Signature: (self, nodes_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getAnnouncementData

- Kind: method
- Signature: (self, nodeCD, path, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getNewCost

- Kind: method
- Signature: (self, vehicleCD, level, oldCost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getNodeData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getNodesToInvalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getRootUnlocksDescrs

- Kind: method
- Signature: (self, rootItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadAnnouncement

- Kind: method
- Signature: (self, rootItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadAutoUnlockItems

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadItems

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadRoot

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadTopLevel

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._mayObtainForMoney

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._needLast2BuyFlag

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._setModuleInstaller

- Kind: method
- Signature: (cls, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.clearRootCD

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getNationID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getRootCD

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getRootItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getRootNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getTopLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getTopLevelByItemCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getUrgentIds

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateHovered

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateUnlocks

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateVehicleCollectorState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.isInstallItemsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.isRedrawNodes

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.setRootCD

- Kind: method
- Signature: (cls, cd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SelectedNation__index", 
    "byDefault", 
    "clear", 
    "getIndex", 
    "getName", 
    "select"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.byDefault

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.getIndex

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.getName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.select

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.SoftException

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

### gui.Scaleform.daapi.view.lobby.techtree.data.UnlockProps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "makeTuple"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.UnlockProps.makeTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.UnlockProps"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehTotalXP", 
    "getVehXP", 
    "isSeqUnlocked", 
    "isUnlocked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats.getVehTotalXP

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats.getVehXP

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats.isSeqUnlocked

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats.isUnlocked

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_cache", 
    "_vClassInfo", 
    "clear", 
    "dump"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper.dump

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "_addNode", 
    "_addStateFlag", 
    "_canSell", 
    "_change2LastToBuy", 
    "_change2Unlocked", 
    "_checkBuyingActionState", 
    "_checkCollectibleActionState", 
    "_checkExpiredRent", 
    "_checkMoney", 
    "_checkRentableState", 
    "_checkRestoreState", 
    "_checkTechTreeEvents", 
    "_checkTradeInState", 
    "_getBlueprintsProps", 
    "_getNodesToInvalidate", 
    "_getNodesWereInBattle", 
    "_invalidateMoney", 
    "_invalidateXP", 
    "_isLastUnlocked", 
    "_isVehicleCanBeChanged", 
    "_mayObtainForMoney", 
    "_needLast2BuyFlag", 
    "clear", 
    "dump", 
    "getInventoryVehicles", 
    "getItem", 
    "getNodeByItemCD", 
    "getNodes", 
    "getRootItem", 
    "getUnlockStats", 
    "getVehicleCDs", 
    "invalidateBlueprints", 
    "invalidateCredits", 
    "invalidateDiscounts", 
    "invalidateElites", 
    "invalidateFreeXP", 
    "invalidateGold", 
    "invalidateInventory", 
    "invalidateLocks", 
    "invalidatePrbState", 
    "invalidateRestore", 
    "invalidateVTypeXP", 
    "isHasVehicles", 
    "limitedUIController", 
    "prbDispatcher", 
    "tradeIn"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._addNode

- Kind: method
- Signature: (self, nodeCD, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._addStateFlag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._canSell

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._change2LastToBuy

- Kind: method
- Signature: (self, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._change2Unlocked

- Kind: method
- Signature: (self, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkBuyingActionState

- Kind: method
- Signature: (self, state, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkCollectibleActionState

- Kind: method
- Signature: (self, state, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkExpiredRent

- Kind: method
- Signature: (self, state, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkMoney

- Kind: method
- Signature: (self, state, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkRentableState

- Kind: method
- Signature: (self, state, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkRestoreState

- Kind: method
- Signature: (self, state, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkTechTreeEvents

- Kind: method
- Signature: (self, state, guiItem, unlockProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkTradeInState

- Kind: method
- Signature: (self, state, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._getBlueprintsProps

- Kind: method
- Signature: (self, vehicleCD, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._getNodesToInvalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._getNodesWereInBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._invalidateMoney

- Kind: method
- Signature: (self, nodes_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._invalidateXP

- Kind: method
- Signature: (self, nodes_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._isLastUnlocked

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._isVehicleCanBeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._mayObtainForMoney

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._needLast2BuyFlag

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.dump

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getInventoryVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getNodeByItemCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getNodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getRootItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getUnlockStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getVehicleCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateBlueprints

- Kind: method
- Signature: (self, blueprints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateCredits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateDiscounts

- Kind: method
- Signature: (self, discountTargets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateElites

- Kind: method
- Signature: (self, elites)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateFreeXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateGold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateInventory

- Kind: method
- Signature: (self, nodeCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateLocks

- Kind: method
- Signature: (self, locks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidatePrbState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateRestore

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateVTypeXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.isHasVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
}

### gui.Scaleform.daapi.view.lobby.techtree.data._checkCollectibleEnabled

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.data._logger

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

### gui.Scaleform.daapi.view.lobby.techtree.data.canBuyGoldForItemThroughWeb

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.data.chain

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

### gui.Scaleform.daapi.view.lobby.techtree.data.choice

- Kind: function
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.data.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.techtree.data.getInstalledModulesCDs

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.data.getTypeOfCD

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.data.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.data.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.data.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.data.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.data.viewvalues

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

- gui.Scaleform.daapi.view.lobby.techtree.data.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController.version (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ITradeInController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._ModuleDependencies__addConflicted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._ModuleDependencies__getSuitableModulesForGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._ModuleDependencies__initConflictedList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._getModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies._installModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.clearConflictedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.getConflictedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.getSuitableChassis (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.hasConflicted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies.updateConflicted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ModuleDependencies — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE_FLAGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.addIfNot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.canTradeIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.canTradeOff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.change2Unlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.changeLast2Buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.hasBlueprints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.inInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isActionVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isAnnouncement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isAvailable2Buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isAvailable2Sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isAvailable2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isBuyForCredits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isBuyForGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isCollectible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isCollectibleActionVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isNext2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isPremium (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isRentAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isRentalOver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isVehicleCanBeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.isWasInBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.printStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.removeIfHas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE.setNext2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NODE_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._NationTreeData__isInInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._canSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._change2Unlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._change2UnlockedByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._changeNext2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._changePreviouslyUnlockedByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._findActionNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._findSelectedNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._makeAnnouncementNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._makeRealExposedNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData._needLast2BuyFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.getRootItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.invalidateUnlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.invalidateXpCosts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.NationTreeData — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._ResearchItemsData__fixLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._ResearchItemsData__fixPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._addTopNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._canSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._findNext2UnlockItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getAnnouncementData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getNewCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getNodeData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getNodesToInvalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._getRootUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadAnnouncement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadAutoUnlockItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadRoot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._loadTopLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._mayObtainForMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._needLast2BuyFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData._setModuleInstaller (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.clearRootCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getNationID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getRootCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getRootItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getRootNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getTopLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getTopLevelByItemCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.getUrgentIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateUnlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.invalidateVehicleCollectorState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.isInstallItemsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.isRedrawNodes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData.setRootCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.byDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.getIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.SelectedNation — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.UnlockProps — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.UnlockProps.makeTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.UnlockProps — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats.getVehTotalXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats.getVehXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats.isSeqUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats.isUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data.UnlockStats — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper.dump (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._BaseDumper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._addNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._addStateFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._canSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._change2LastToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._change2Unlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkBuyingActionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkCollectibleActionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkExpiredRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkRestoreState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkTechTreeEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._checkTradeInState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._getBlueprintsProps (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._getNodesToInvalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._getNodesWereInBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._invalidateMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._invalidateXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._isLastUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._isVehicleCanBeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._mayObtainForMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData._needLast2BuyFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.dump (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getInventoryVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getNodeByItemCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getNodes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getRootItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getUnlockStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.getVehicleCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateBlueprints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateCredits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateElites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateFreeXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateLocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidatePrbState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.invalidateVTypeXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.isHasVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData.prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.data — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.techtree.data — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.techtree.data — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.techtree.data — IMPORTS → gui.Scaleform.daapi.view.lobby.techtree.nodes (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.data — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.data — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.data — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.data — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:03Z | runtime_introspection | Read-only REPL inventory: 259 symbols and 253 relationships.
