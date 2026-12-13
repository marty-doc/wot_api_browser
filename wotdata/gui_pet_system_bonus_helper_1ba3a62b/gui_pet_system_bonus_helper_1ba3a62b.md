# gui.pet_system.bonus_helper runtime API

- Module: gui.pet_system.bonus_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:33Z
- Symbols: 68
- Resources: 0

## Runtime symbols

### gui.pet_system.bonus_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BonusItem", 
    "BonusNameToPromoStr", 
    "BonusResource", 
    "IPetSystemController", 
    "PET_SYSTEM_RESOURCE_TO_TEXT", 
    "PetBonusModel", 
    "PromoBonus", 
    "dependency", 
    "namedtuple", 
    "typing"
  ]
}

### gui.pet_system.bonus_helper.BonusItem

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

### gui.pet_system.bonus_helper.BonusItem.getActiveBonus

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

### gui.pet_system.bonus_helper.BonusItem.getAppliedBonusCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

### gui.pet_system.bonus_helper.BonusItem.getAvailableBonuses

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

### gui.pet_system.bonus_helper.BonusItem.getBonusName

- Kind: method
- Signature: (cls, bonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

### gui.pet_system.bonus_helper.BonusItem.getBonusResource

- Kind: method
- Signature: (cls, bonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

### gui.pet_system.bonus_helper.BonusItem.getBonusValue

- Kind: method
- Signature: (cls, bonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

### gui.pet_system.bonus_helper.BonusItem.getBonusesPerDay

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

### gui.pet_system.bonus_helper.BonusItem.getPetBonusConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

### gui.pet_system.bonus_helper.BonusItem.getPetBonuses

- Kind: method
- Signature: (cls, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

### gui.pet_system.bonus_helper.BonusItem.packBonusModelData

- Kind: method
- Signature: (cls, bonusIDs, bonusModelsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.BonusItem"
}

### gui.pet_system.bonus_helper.BonusResource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Bonus(resourceType, resourceValue, isPercent)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isPercent", 
    "resourceType", 
    "resourceValue"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.pet_system.bonus_helper.BonusResource._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.BonusResource"
}

### gui.pet_system.bonus_helper.BonusResource._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Bonus object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.BonusResource"
}

### gui.pet_system.bonus_helper.BonusResource._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Bonus object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.BonusResource"
}

### gui.pet_system.bonus_helper.BonusResource.isPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.BonusResource"
}

### gui.pet_system.bonus_helper.BonusResource.resourceType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.BonusResource"
}

### gui.pet_system.bonus_helper.BonusResource.resourceValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.BonusResource"
}

### gui.pet_system.bonus_helper.IPetSystemController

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

### gui.pet_system.bonus_helper.IPetSystemController.addPetDev

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.buyPet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.canInteractInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.changePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.checkBonusCapsForPetBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.commandSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.getActiveEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.getActivePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.getAvailableBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.getAvailableNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.getBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.getGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.getPetEventConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.getPetIDInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.getPetSynergyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.getPetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.getPetsPromoConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.getUnlockedAndPromoPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.getUnlockedPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.haveActivePromotion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.isFirstClickEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.isInEventFullscreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.isInStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.isPetInHangarPromoting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.onStorageEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.onStorageExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.petInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.petProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.selectActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.selectPetName

- Kind: method
- Signature: (self, petID, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.selectPetStateBehavior

- Kind: method
- Signature: (self, stateBehavior)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.sendFirstClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.showEventView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.IPetSystemController.storageProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.bonus_helper.IPetSystemController"
}

### gui.pet_system.bonus_helper.PetBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getName", 
    "getValue", 
    "setId", 
    "setName", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.pet_system.bonus_helper.PetBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.PetBonusModel"
}

### gui.pet_system.bonus_helper.PetBonusModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.PetBonusModel"
}

### gui.pet_system.bonus_helper.PetBonusModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.PetBonusModel"
}

### gui.pet_system.bonus_helper.PetBonusModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.PetBonusModel"
}

### gui.pet_system.bonus_helper.PetBonusModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.PetBonusModel"
}

### gui.pet_system.bonus_helper.PetBonusModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.PetBonusModel"
}

### gui.pet_system.bonus_helper.PetBonusModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.bonus_helper.PetBonusModel"
}

### gui.pet_system.bonus_helper.PromoBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BONDS", 
    "CREDITS", 
    "CREW", 
    "EVENTS", 
    "SHOWOFF", 
    "TANKXP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.pet_system.bonus_helper.namedtuple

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

- gui.pet_system.bonus_helper.BonusItem — DECLARES_METHOD → gui.pet_system.bonus_helper.BonusItem.getActiveBonus (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem — DECLARES_METHOD → gui.pet_system.bonus_helper.BonusItem.getAppliedBonusCount (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem — DECLARES_METHOD → gui.pet_system.bonus_helper.BonusItem.getAvailableBonuses (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem — DECLARES_METHOD → gui.pet_system.bonus_helper.BonusItem.getBonusName (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem — DECLARES_METHOD → gui.pet_system.bonus_helper.BonusItem.getBonusResource (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem — DECLARES_METHOD → gui.pet_system.bonus_helper.BonusItem.getBonusValue (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem — DECLARES_METHOD → gui.pet_system.bonus_helper.BonusItem.getBonusesPerDay (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem — DECLARES_METHOD → gui.pet_system.bonus_helper.BonusItem.getPetBonusConfig (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem — DECLARES_METHOD → gui.pet_system.bonus_helper.BonusItem.getPetBonuses (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem — DECLARES_METHOD → gui.pet_system.bonus_helper.BonusItem.packBonusModelData (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.bonus_helper.BonusResource — DECLARES_METHOD → gui.pet_system.bonus_helper.BonusResource._asdict (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusResource — DECLARES_METHOD → gui.pet_system.bonus_helper.BonusResource._make (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusResource — DECLARES_METHOD → gui.pet_system.bonus_helper.BonusResource._replace (Runtime class dictionary)
- gui.pet_system.bonus_helper.BonusResource — DECLARES_PROPERTY → gui.pet_system.bonus_helper.BonusResource.isPercent (Runtime property descriptor)
- gui.pet_system.bonus_helper.BonusResource — DECLARES_PROPERTY → gui.pet_system.bonus_helper.BonusResource.resourceType (Runtime property descriptor)
- gui.pet_system.bonus_helper.BonusResource — DECLARES_PROPERTY → gui.pet_system.bonus_helper.BonusResource.resourceValue (Runtime property descriptor)
- gui.pet_system.bonus_helper.BonusResource — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.buyPet (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.changePet (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.bonus_helper.IPetSystemController.showEventView (Runtime class dictionary)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.bonus_helper.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.bonus_helper.IPetSystemController.commandSender (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.bonus_helper.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.bonus_helper.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.bonus_helper.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.bonus_helper.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.bonus_helper.IPetSystemController.petProxy (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.bonus_helper.IPetSystemController.requester (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.bonus_helper.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.pet_system.bonus_helper.IPetSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.pet_system.bonus_helper.PetBonusModel — DECLARES_METHOD → gui.pet_system.bonus_helper.PetBonusModel._initialize (Runtime class dictionary)
- gui.pet_system.bonus_helper.PetBonusModel — DECLARES_METHOD → gui.pet_system.bonus_helper.PetBonusModel.getId (Runtime class dictionary)
- gui.pet_system.bonus_helper.PetBonusModel — DECLARES_METHOD → gui.pet_system.bonus_helper.PetBonusModel.getName (Runtime class dictionary)
- gui.pet_system.bonus_helper.PetBonusModel — DECLARES_METHOD → gui.pet_system.bonus_helper.PetBonusModel.getValue (Runtime class dictionary)
- gui.pet_system.bonus_helper.PetBonusModel — DECLARES_METHOD → gui.pet_system.bonus_helper.PetBonusModel.setId (Runtime class dictionary)
- gui.pet_system.bonus_helper.PetBonusModel — DECLARES_METHOD → gui.pet_system.bonus_helper.PetBonusModel.setName (Runtime class dictionary)
- gui.pet_system.bonus_helper.PetBonusModel — DECLARES_METHOD → gui.pet_system.bonus_helper.PetBonusModel.setValue (Runtime class dictionary)
- gui.pet_system.bonus_helper.PetBonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.pet_system.bonus_helper.PromoBonus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.pet_system.bonus_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.pet_system.bonus_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:33Z | runtime_introspection | Read-only REPL inventory: 68 symbols and 68 relationships.
