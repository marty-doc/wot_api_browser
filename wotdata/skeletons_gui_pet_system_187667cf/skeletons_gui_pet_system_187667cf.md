# skeletons.gui.pet_system runtime API

- Module: skeletons.gui.pet_system
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:03Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### skeletons.gui.pet_system

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IGameController", 
    "IPetSystemController", 
    "absolute_import", 
    "typing"
  ]
}

### skeletons.gui.pet_system.IGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.pet_system.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

### skeletons.gui.pet_system.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

### skeletons.gui.pet_system.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

### skeletons.gui.pet_system.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

### skeletons.gui.pet_system.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

### skeletons.gui.pet_system.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

### skeletons.gui.pet_system.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

### skeletons.gui.pet_system.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

### skeletons.gui.pet_system.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

### skeletons.gui.pet_system.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

### skeletons.gui.pet_system.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IGameController"
}

### skeletons.gui.pet_system.IPetSystemController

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

### skeletons.gui.pet_system.IPetSystemController.addPetDev

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.buyPet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.canInteractInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.changePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.checkBonusCapsForPetBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.commandSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.getActiveEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.getActivePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.getAvailableBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.getAvailableNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.getBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.getGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.getPetEventConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.getPetIDInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.getPetSynergyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.getPetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.getPetsPromoConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.getUnlockedAndPromoPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.getUnlockedPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.haveActivePromotion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.isFirstClickEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.isInEventFullscreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.isInStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.isPetInHangarPromoting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.onStorageEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.onStorageExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.petInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.petProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.selectActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.selectPetName

- Kind: method
- Signature: (self, petID, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.selectPetStateBehavior

- Kind: method
- Signature: (self, stateBehavior)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.sendFirstClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.showEventView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

### skeletons.gui.pet_system.IPetSystemController.storageProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.pet_system.IPetSystemController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.pet_system.IGameController — DECLARES_METHOD → skeletons.gui.pet_system.IGameController.fini (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController — DECLARES_METHOD → skeletons.gui.pet_system.IGameController.init (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController — DECLARES_METHOD → skeletons.gui.pet_system.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController — DECLARES_METHOD → skeletons.gui.pet_system.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController — DECLARES_METHOD → skeletons.gui.pet_system.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController — DECLARES_METHOD → skeletons.gui.pet_system.IGameController.onConnected (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController — DECLARES_METHOD → skeletons.gui.pet_system.IGameController.onDisconnected (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController — DECLARES_METHOD → skeletons.gui.pet_system.IGameController.onLobbyInited (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController — DECLARES_METHOD → skeletons.gui.pet_system.IGameController.onLobbyStarted (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController — DECLARES_METHOD → skeletons.gui.pet_system.IGameController.onServerReplayEntering (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController — DECLARES_METHOD → skeletons.gui.pet_system.IGameController.onServerReplayExiting (Runtime class dictionary)
- skeletons.gui.pet_system.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.addPetDev (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.addSynergyDev (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.buyPet (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.changePet (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.getActiveEvent (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.getActivePet (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.getAvailableNames (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.getBonusConfig (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.getPetsConfig (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.getStateBehavior (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.onStorageEntered (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.onStorageExited (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.selectActivePet (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.selectPetName (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.sendFirstClick (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_METHOD → skeletons.gui.pet_system.IPetSystemController.showEventView (Runtime class dictionary)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_PROPERTY → skeletons.gui.pet_system.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_PROPERTY → skeletons.gui.pet_system.IPetSystemController.commandSender (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_PROPERTY → skeletons.gui.pet_system.IPetSystemController.isEnabled (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_PROPERTY → skeletons.gui.pet_system.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_PROPERTY → skeletons.gui.pet_system.IPetSystemController.isInStorage (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_PROPERTY → skeletons.gui.pet_system.IPetSystemController.petInHangar (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_PROPERTY → skeletons.gui.pet_system.IPetSystemController.petProxy (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_PROPERTY → skeletons.gui.pet_system.IPetSystemController.requester (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController — DECLARES_PROPERTY → skeletons.gui.pet_system.IPetSystemController.storageProxy (Runtime property descriptor)
- skeletons.gui.pet_system.IPetSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.pet_system — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:03Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 52 relationships.
