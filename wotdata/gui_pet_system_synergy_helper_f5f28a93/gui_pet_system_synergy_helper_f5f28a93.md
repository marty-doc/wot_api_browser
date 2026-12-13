# gui.pet_system.synergy_helper runtime API

- Module: gui.pet_system.synergy_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:35Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.pet_system.synergy_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "IPetSystemController", 
    "SynergyItem", 
    "SynergyProgress", 
    "dependency", 
    "namedtuple", 
    "typing"
  ]
}

### gui.pet_system.synergy_helper.IPetSystemController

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

### gui.pet_system.synergy_helper.IPetSystemController.addPetDev

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.buyPet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.canInteractInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.changePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.checkBonusCapsForPetBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.commandSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.getActiveEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.getActivePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.getAvailableBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.getAvailableNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.getBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.getGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.getPetEventConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.getPetIDInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.getPetSynergyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.getPetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.getPetsPromoConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.getUnlockedAndPromoPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.getUnlockedPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.haveActivePromotion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.isFirstClickEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.isInEventFullscreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.isInStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.isPetInHangarPromoting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.onStorageEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.onStorageExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.petInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.petProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.selectActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.selectPetName

- Kind: method
- Signature: (self, petID, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.selectPetStateBehavior

- Kind: method
- Signature: (self, stateBehavior)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.sendFirstClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.showEventView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.IPetSystemController.storageProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.IPetSystemController"
}

### gui.pet_system.synergy_helper.SynergyItem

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

### gui.pet_system.synergy_helper.SynergyItem.getSynergyLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.SynergyItem"
}

### gui.pet_system.synergy_helper.SynergyItem.getSynergyLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.SynergyItem"
}

### gui.pet_system.synergy_helper.SynergyItem.getSynergyPoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.SynergyItem"
}

### gui.pet_system.synergy_helper.SynergyItem.getSynergyProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.SynergyItem"
}

### gui.pet_system.synergy_helper.SynergyItem.isFirstClickSynergyAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.SynergyItem"
}

### gui.pet_system.synergy_helper.SynergyItem.isMaxSynergyLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.SynergyItem"
}

### gui.pet_system.synergy_helper.SynergyProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SynergyProgress(cPoints, maxPoints)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cPoints", 
    "maxPoints"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.pet_system.synergy_helper.SynergyProgress._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.SynergyProgress"
}

### gui.pet_system.synergy_helper.SynergyProgress._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SynergyProgress object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.SynergyProgress"
}

### gui.pet_system.synergy_helper.SynergyProgress._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SynergyProgress object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.pet_system.synergy_helper.SynergyProgress"
}

### gui.pet_system.synergy_helper.SynergyProgress.cPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.SynergyProgress"
}

### gui.pet_system.synergy_helper.SynergyProgress.maxPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.synergy_helper.SynergyProgress"
}

### gui.pet_system.synergy_helper.namedtuple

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

- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.buyPet (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.changePet (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.synergy_helper.IPetSystemController.showEventView (Runtime class dictionary)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.synergy_helper.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.synergy_helper.IPetSystemController.commandSender (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.synergy_helper.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.synergy_helper.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.synergy_helper.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.synergy_helper.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.synergy_helper.IPetSystemController.petProxy (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.synergy_helper.IPetSystemController.requester (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.synergy_helper.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.pet_system.synergy_helper.IPetSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.pet_system.synergy_helper.SynergyItem — DECLARES_METHOD → gui.pet_system.synergy_helper.SynergyItem.getSynergyLevel (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyItem — DECLARES_METHOD → gui.pet_system.synergy_helper.SynergyItem.getSynergyLevels (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyItem — DECLARES_METHOD → gui.pet_system.synergy_helper.SynergyItem.getSynergyPoints (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyItem — DECLARES_METHOD → gui.pet_system.synergy_helper.SynergyItem.getSynergyProgression (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyItem — DECLARES_METHOD → gui.pet_system.synergy_helper.SynergyItem.isFirstClickSynergyAvailable (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyItem — DECLARES_METHOD → gui.pet_system.synergy_helper.SynergyItem.isMaxSynergyLevel (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.synergy_helper.SynergyProgress — DECLARES_METHOD → gui.pet_system.synergy_helper.SynergyProgress._asdict (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyProgress — DECLARES_METHOD → gui.pet_system.synergy_helper.SynergyProgress._make (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyProgress — DECLARES_METHOD → gui.pet_system.synergy_helper.SynergyProgress._replace (Runtime class dictionary)
- gui.pet_system.synergy_helper.SynergyProgress — DECLARES_PROPERTY → gui.pet_system.synergy_helper.SynergyProgress.cPoints (Runtime property descriptor)
- gui.pet_system.synergy_helper.SynergyProgress — DECLARES_PROPERTY → gui.pet_system.synergy_helper.SynergyProgress.maxPoints (Runtime property descriptor)
- gui.pet_system.synergy_helper.SynergyProgress — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.pet_system.synergy_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.pet_system.synergy_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:35Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 54 relationships.
