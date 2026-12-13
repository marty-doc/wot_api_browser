# gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip runtime API

- Module: gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:35Z
- Symbols: 105
- Resources: 0

## Runtime symbols

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BonusItem", 
    "BonusNameToPromoStr", 
    "IPetSystemController", 
    "PetItem", 
    "PetStorageTooltip", 
    "PetStorageTooltipModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency"
  ]
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem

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

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getActiveBonus

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getAppliedBonusCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getAvailableBonuses

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getBonusName

- Kind: method
- Signature: (cls, bonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getBonusResource

- Kind: method
- Signature: (cls, bonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getBonusValue

- Kind: method
- Signature: (cls, bonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getBonusesPerDay

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getPetBonusConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getPetBonuses

- Kind: method
- Signature: (cls, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.packBonusModelData

- Kind: method
- Signature: (cls, bonusIDs, bonusModelsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController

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

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.addPetDev

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.buyPet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.canInteractInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.changePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.checkBonusCapsForPetBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.commandSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getActiveEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getActivePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getAvailableBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getAvailableNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetEventConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetIDInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetSynergyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetsPromoConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getUnlockedAndPromoPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getUnlockedPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.haveActivePromotion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isFirstClickEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isInEventFullscreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isInStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isPetInHangarPromoting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.onStorageEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.onStorageExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.petInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.petProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.selectActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.selectPetName

- Kind: method
- Signature: (self, petID, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.selectPetStateBehavior

- Kind: method
- Signature: (self, stateBehavior)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.sendFirstClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.showEventView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.storageProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem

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

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getActivePetID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getCurrentNameId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getDefaultNameId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getIsDefaultNameLocked

- Kind: method
- Signature: (cls, petId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getPetBreed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getPetName

- Kind: method
- Signature: (cls, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getPetType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getPetsConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_PetStorageTooltip__petController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getBonusValue", 
    "getBreedName", 
    "getCurrentBattleCount", 
    "getIsUnsuitableMode", 
    "getPetID", 
    "getPetNameID", 
    "getPetType", 
    "getTotalBattleCount", 
    "setBonusName", 
    "setBonusValue", 
    "setBreedName", 
    "setCurrentBattleCount", 
    "setIsUnsuitableMode", 
    "setPetID", 
    "setPetNameID", 
    "setPetType", 
    "setTotalBattleCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getBonusName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getBonusValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getBreedName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getCurrentBattleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getIsUnsuitableMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getPetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getPetNameID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getPetType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getTotalBattleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setBonusName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setBonusValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setBreedName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setCurrentBattleCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setIsUnsuitableMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setPetID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setPetNameID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setPetType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setTotalBattleCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings"
}

### gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getActiveBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getAppliedBonusCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getAvailableBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getBonusName (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getBonusResource (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getBonusValue (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getBonusesPerDay (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getPetBonusConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.getPetBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem.packBonusModelData (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.BonusItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.buyPet (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.changePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.showEventView (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.commandSender (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.petProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.requester (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.IPetSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getActivePetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getCurrentNameId (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getDefaultNameId (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getIsDefaultNameLocked (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getPetBreed (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getPetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getPetType (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getBonusName (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getBonusValue (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getBreedName (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getCurrentBattleCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getIsUnsuitableMode (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getPetType (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.getTotalBattleCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setBonusName (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setBonusValue (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setBreedName (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setCurrentBattleCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setIsUnsuitableMode (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setPetType (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel.setTotalBattleCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.PetStorageTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.pet_storage_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:01:21Z | runtime_introspection | Read-only REPL inventory: 105 symbols and 107 relationships.
