# gui.impl.lobby.pet_system.pet_storage_view runtime API

- Module: gui.impl.lobby.pet_system.pet_storage_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:35Z
- Symbols: 280
- Resources: 0

## Runtime symbols

### gui.impl.lobby.pet_system.pet_storage_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "BonusItem", 
    "BonusNameToPromoStr", 
    "EVENT_BUS_SCOPE", 
    "ILobbyContext", 
    "IPetSystemController", 
    "MODEL_STATE_MAPPING", 
    "PetCardModel", 
    "PetItem", 
    "PetNameModel", 
    "PetStateBehavior", 
    "PetStorageView", 
    "PetStorageViewModel", 
    "PetStorageViewWindow", 
    "PetUISettings", 
    "PromoPetItem", 
    "PromoSource", 
    "R", 
    "STATE_MAPPING", 
    "SelectActivePetProcessor", 
    "SelectPetActiveBonusProcessor", 
    "SelectPetNameProcessor", 
    "SelectPetStateProcessor", 
    "SynergyItem", 
    "SynergyStateEnum", 
    "SynergyTooltip", 
    "URLMacros", 
    "ViewComponent", 
    "VisibilityStateEnum", 
    "WindowFlags", 
    "WindowImpl", 
    "_logger", 
    "adisp_process", 
    "chain", 
    "collectDynamicPetPromoInfoPresenters", 
    "dependency", 
    "events_constants", 
    "fillStringsArray", 
    "first", 
    "g_eventBus", 
    "logging", 
    "pet_constants", 
    "showHangar", 
    "showMissions", 
    "showPetInfoPage", 
    "showShop"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "getActiveBonus", 
    "getAppliedBonusCount", 
    "getAvailableBonuses", 
    "getBonusName", 
    "getBonusResource", 
    "getBonusValue", 
    "getBonusesPerDay", 
    "getPetBonusConfig", 
    "getPetBonuses", 
    "packBonusModelData", 
    "petController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getActiveBonus

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getAppliedBonusCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getAvailableBonuses

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getBonusName

- Kind: method
- Signature: (cls, bonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getBonusResource

- Kind: method
- Signature: (cls, bonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getBonusValue

- Kind: method
- Signature: (cls, bonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getBonusesPerDay

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getPetBonusConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getPetBonuses

- Kind: method
- Signature: (cls, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.BonusItem.packBonusModelData

- Kind: method
- Signature: (cls, bonusIDs, bonusModelsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.BonusItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext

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

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.addPetDev

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.buyPet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.canInteractInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.changePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.checkBonusCapsForPetBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.commandSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getActiveEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getActivePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getAvailableBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getAvailableNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetEventConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetIDInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetSynergyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetsPromoConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getUnlockedAndPromoPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getUnlockedPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.haveActivePromotion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isFirstClickEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isInEventFullscreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isInStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isPetInHangarPromoting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.onStorageEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.onStorageExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.petInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.petProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.selectActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.selectPetName

- Kind: method
- Signature: (self, petID, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.selectPetStateBehavior

- Kind: method
- Signature: (self, stateBehavior)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.sendFirstClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.showEventView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.storageProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getBonusValue", 
    "getIsMaxSynergyLevel", 
    "getIsNew", 
    "getPetID", 
    "getPetNameID", 
    "setBonusName", 
    "setBonusValue", 
    "setIsMaxSynergyLevel", 
    "setIsNew", 
    "setPetID", 
    "setPetNameID"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getBonusName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getBonusValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getIsMaxSynergyLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getPetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getPetNameID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setBonusName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setBonusValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setIsMaxSynergyLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setPetID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setPetNameID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetCardModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getActivePetID", 
    "getCurrentNameId", 
    "getDefaultNameId", 
    "getIsDefaultNameLocked", 
    "getPetBreed", 
    "getPetName", 
    "getPetType", 
    "getPetsConfig", 
    "lobbyContext", 
    "petController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.PetItem.getActivePetID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetItem.getCurrentNameId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetItem.getDefaultNameId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetItem.getIsDefaultNameLocked

- Kind: method
- Signature: (cls, petId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetItem.getPetBreed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetItem.getPetName

- Kind: method
- Signature: (cls, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetItem.getPetType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetItem.getPetsConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetNameModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsNew", 
    "getPetNameID", 
    "setIsNew", 
    "setPetNameID"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.PetNameModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetNameModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetNameModel.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetNameModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetNameModel.getPetNameID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetNameModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetNameModel.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetNameModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetNameModel.setPetNameID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetNameModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStateBehavior

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BASIC", 
    "CALM", 
    "HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_PetStorageView__getSynergyState", 
    "_PetStorageView__markPromoAsSeen", 
    "_PetStorageView__onBonusSelect", 
    "_PetStorageView__onCardSelect", 
    "_PetStorageView__onClose", 
    "_PetStorageView__onPetSelect", 
    "_PetStorageView__onServerSettingsChanged", 
    "_PetStorageView__onToGameView", 
    "_PetStorageView__onToPurchase", 
    "_PetStorageView__onUpdateActivePet", 
    "_PetStorageView__onUpdateSynergy", 
    "_PetStorageView__onUpdateUnlockedPetsIDs", 
    "_PetStorageView__openInfoPage", 
    "_PetStorageView__petController", 
    "_PetStorageView__setActivePet", 
    "_PetStorageView__setNames", 
    "_PetStorageView__sortNames", 
    "_PetStorageView__tryToShowEvent", 
    "_PetStorageView__update", 
    "_PetStorageView__updateBonusCount", 
    "_PetStorageView__updateBonuses", 
    "_PetStorageView__updateCards", 
    "_PetStorageView__updateNameList", 
    "_PetStorageView__updatePetData", 
    "_PetStorageView__updatePetName", 
    "_PetStorageView__updateSeenNames", 
    "_PetStorageView__updateStateBehavior", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "closeWindow", 
    "createToolTipContent", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__getSynergyState

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__markPromoAsSeen

- Kind: method
- Signature: (self, petId, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onBonusSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onCardSelect

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onPetSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onToGameView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onToPurchase

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onUpdateActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onUpdateSynergy

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onUpdateUnlockedPetsIDs

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__openInfoPage

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__setActivePet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__setNames

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__sortNames

- Kind: method
- Signature: (nameIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__tryToShowEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateBonusCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateCards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateNameList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updatePetData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updatePetName

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateSeenNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateStateBehavior

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView.closeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageView"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "_initialize", 
    "getActivePetID", 
    "getBonuses", 
    "getBonusesType", 
    "getBreedName", 
    "getCards", 
    "getCardsType", 
    "getCurrentCount", 
    "getHasNewNames", 
    "getHasUniqueName", 
    "getIsPetSelected", 
    "getIsUnsuitableMode", 
    "getPetID", 
    "getPetNameID", 
    "getPetNames", 
    "getPetNamesType", 
    "getPetType", 
    "getPromotionModelType", 
    "getSelectedBonus", 
    "getSynergyState", 
    "getTotalCount", 
    "getVisibilityState", 
    "onBonusSelect", 
    "onCardSelect", 
    "onClose", 
    "onCloseNameSelection", 
    "onInfoPageOpen", 
    "onPetSelect", 
    "onSaveName", 
    "onSaveVisibility", 
    "promotionModel", 
    "setActivePetID", 
    "setBonuses", 
    "setBreedName", 
    "setCards", 
    "setCurrentCount", 
    "setHasNewNames", 
    "setHasUniqueName", 
    "setIsPetSelected", 
    "setIsUnsuitableMode", 
    "setPetID", 
    "setPetNameID", 
    "setPetNames", 
    "setPetType", 
    "setSelectedBonus", 
    "setSynergyState", 
    "setTotalCount", 
    "setVisibilityState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getActivePetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getBreedName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getCards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getCardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getCurrentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getHasNewNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getHasUniqueName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getIsPetSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getIsUnsuitableMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetNameID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetNamesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPromotionModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getSelectedBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getSynergyState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getVisibilityState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.promotionModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setActivePetID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setBreedName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setCards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setCurrentCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setHasNewNames

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setHasUniqueName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setIsPetSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setIsUnsuitableMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setPetID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setPetNameID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setPetNames

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setPetType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setSelectedBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setSynergyState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setTotalCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setVisibilityState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_getSetting", 
    "_setSetting", 
    "addSeenPromoPetID", 
    "getLastSeenSynergyLevel", 
    "getSeenInStoragePetIDs", 
    "getSeenPetNameIDs", 
    "getSeenPromoPetIDs", 
    "setLastSeenSynergyLevel", 
    "setSeenInStoragePetIDs", 
    "setSeenPetNameIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings._getSetting

- Kind: method
- Signature: (cls, settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings._setSetting

- Kind: method
- Signature: (cls, settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.addSeenPromoPetID

- Kind: method
- Signature: (cls, seenPetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.getLastSeenSynergyLevel

- Kind: method
- Signature: (cls, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.getSeenInStoragePetIDs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.getSeenPetNameIDs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.getSeenPromoPetIDs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.setLastSeenSynergyLevel

- Kind: method
- Signature: (cls, petID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.setSeenInStoragePetIDs

- Kind: method
- Signature: (cls, seenPetIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

### gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.setSeenPetNameIDs

- Kind: method
- Signature: (cls, seenPetNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PetUISettings"
}

### gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getCurrentNameId", 
    "getPetBenefits", 
    "getPetsPromoConfig", 
    "getPromoShopUrl", 
    "getPromoUrl"
  ], 
  "bases": [
    "gui.pet_system.pet_item_helper.PetItem"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getCurrentNameId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getPetBenefits

- Kind: method
- Signature: (cls, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getPetsPromoConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getPromoShopUrl

- Kind: method
- Signature: (cls, petId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getPromoUrl

- Kind: method
- Signature: (cls, petId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.PromoSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "QUEST_PROGRESSION", 
    "SHOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.SelectActivePetProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.SelectActivePetProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SelectActivePetProcessor"
}

### gui.impl.lobby.pet_system.pet_storage_view.SelectPetActiveBonusProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.SelectPetActiveBonusProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SelectPetActiveBonusProcessor"
}

### gui.impl.lobby.pet_system.pet_storage_view.SelectPetNameProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.SelectPetNameProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SelectPetNameProcessor"
}

### gui.impl.lobby.pet_system.pet_storage_view.SelectPetStateProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.SelectPetStateProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SelectPetStateProcessor"
}

### gui.impl.lobby.pet_system.pet_storage_view.SynergyItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getSynergyLevel", 
    "getSynergyLevels", 
    "getSynergyPoints", 
    "getSynergyProgression", 
    "isFirstClickSynergyAvailable", 
    "isMaxSynergyLevel", 
    "petController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.getSynergyLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.getSynergyLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.getSynergyPoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.getSynergyProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.isFirstClickSynergyAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.isMaxSynergyLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyItem"
}

### gui.impl.lobby.pet_system.pet_storage_view.SynergyStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "COMPLETE", 
    "INCOMPLETE", 
    "UPDATEDRECENTLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip"
}

### gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip"
}

### gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip"
}

### gui.impl.lobby.pet_system.pet_storage_view.URLMacros

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.URLMacros._getUserMacrosName

- Kind: method
- Signature: (self, macros)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.URLMacros"
}

### gui.impl.lobby.pet_system.pet_storage_view.URLMacros._replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.URLMacros"
}

### gui.impl.lobby.pet_system.pet_storage_view.URLMacros.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.URLMacros"
}

### gui.impl.lobby.pet_system.pet_storage_view.URLMacros.hasMarcos

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.URLMacros"
}

### gui.impl.lobby.pet_system.pet_storage_view.URLMacros.parse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.URLMacros"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.ViewComponent"
}

### gui.impl.lobby.pet_system.pet_storage_view.VisibilityStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ALWAYS", 
    "DISABLEANIMATION", 
    "ONLYINTOPETPLACE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_storage_view.WindowImpl"
}

### gui.impl.lobby.pet_system.pet_storage_view._logger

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

### gui.impl.lobby.pet_system.pet_storage_view.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.pet_system.pet_storage_view.chain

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

### gui.impl.lobby.pet_system.pet_storage_view.collectDynamicPetPromoInfoPresenters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.pet_system.pet_storage_view.fillStringsArray

- Kind: function
- Signature: (strings, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.pet_system.pet_storage_view.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.pet_system.pet_storage_view.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.pet_system.pet_storage_view.showMissions

- Kind: function
- Signature: (tab=, missionID=, groupID=, marathonPrefix=, anchor=, showDetails=True, subTab=, questId=, challengeID=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.pet_system.pet_storage_view.showPetInfoPage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.pet_system.pet_storage_view.showShop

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

- gui.impl.lobby.pet_system.pet_storage_view.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getActiveBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getAppliedBonusCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getAvailableBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getBonusName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getBonusResource (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getBonusValue (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getBonusesPerDay (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getPetBonusConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.BonusItem.getPetBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.BonusItem.packBonusModelData (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.BonusItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.buyPet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.changePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.showEventView (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.commandSender (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.petProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.requester (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.IPetSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetCardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getBonusName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getBonusValue (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getIsMaxSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getIsNew (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.getPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setBonusName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setBonusValue (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setIsMaxSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setIsNew (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetCardModel.setPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetCardModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetItem.getActivePetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetItem.getCurrentNameId (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetItem.getDefaultNameId (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetItem.getIsDefaultNameLocked (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetItem.getPetBreed (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetItem.getPetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetItem.getPetType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetItem.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PetNameModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetNameModel._initialize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetNameModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetNameModel.getIsNew (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetNameModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetNameModel.getPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetNameModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetNameModel.setIsNew (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetNameModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetNameModel.setPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetNameModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PetStateBehavior — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getActivePetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getBreedName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getCards (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getCardsType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getCurrentCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getHasNewNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getHasUniqueName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getIsPetSelected (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getIsUnsuitableMode (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetNamesType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPetType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getPromotionModelType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getSelectedBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getSynergyState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getTotalCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.getVisibilityState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setActivePetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setBreedName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setCards (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setCurrentCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setHasNewNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setHasUniqueName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setIsPetSelected (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setIsUnsuitableMode (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setPetNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setPetType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setSelectedBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setSynergyState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setTotalCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.setVisibilityState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel.promotionModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageViewWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__getSynergyState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__markPromoAsSeen (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onBonusSelect (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onCardSelect (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onClose (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onPetSelect (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onToGameView (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onToPurchase (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onUpdateActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onUpdateSynergy (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__onUpdateUnlockedPetsIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__openInfoPage (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__setActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__setNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__sortNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__tryToShowEvent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__update (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateBonusCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateCards (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateNameList (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updatePetData (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updatePetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateSeenNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._PetStorageView__updateStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._getListeners (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView.closeWindow (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.PetStorageView.viewModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.PetStorageView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetUISettings._getSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetUISettings._setSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.addSeenPromoPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.getLastSeenSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.getSeenInStoragePetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.getSeenPetNameIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.getSeenPromoPetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.setLastSeenSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.setSeenInStoragePetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PetUISettings.setSeenPetNameIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PetUISettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getCurrentNameId (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getPetBenefits (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getPetsPromoConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getPromoShopUrl (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem.getPromoUrl (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.PromoPetItem — INHERITS → gui.pet_system.pet_item_helper.PetItem (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.PromoSource — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SelectActivePetProcessor — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.SelectActivePetProcessor._request (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SelectActivePetProcessor — INHERITS → gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SelectPetActiveBonusProcessor — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.SelectPetActiveBonusProcessor._request (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SelectPetActiveBonusProcessor — INHERITS → gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SelectPetNameProcessor — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.SelectPetNameProcessor._request (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SelectPetNameProcessor — INHERITS → gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SelectPetStateProcessor — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.SelectPetStateProcessor._request (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SelectPetStateProcessor — INHERITS → gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.getSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.getSynergyLevels (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.getSynergyPoints (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.getSynergyProgression (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.isFirstClickSynergyAvailable (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.SynergyItem.isMaxSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.SynergyTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.URLMacros — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.URLMacros — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.URLMacros._replace (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.URLMacros — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.URLMacros.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.URLMacros — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.URLMacros.hasMarcos (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.URLMacros — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.URLMacros.parse (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.URLMacros — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.VisibilityStateEnum — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_storage_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_storage_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_storage_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.pet_system.pet_storage_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.pet_system.pet_storage_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.pet_system.pet_storage_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.pet_system.pet_storage_view — IMPORTS → pet_system_common.pet_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:01:18Z | runtime_introspection | Read-only REPL inventory: 280 symbols and 275 relationships.
