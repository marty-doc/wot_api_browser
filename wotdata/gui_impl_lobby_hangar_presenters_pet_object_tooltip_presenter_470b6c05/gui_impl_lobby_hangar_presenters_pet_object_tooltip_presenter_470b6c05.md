# gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter runtime API

- Module: gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:17Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "EVENT_NAME_FORMAT", 
    "INVALID_EVENT_ID", 
    "INVALID_PET_ID", 
    "IPetSystemController", 
    "PetHangarObject", 
    "PetItem", 
    "PetObjectHoverEvent", 
    "PetObjectTooltipModel", 
    "PetObjectTooltipPresenter", 
    "PetStateBehavior", 
    "PetStorageTooltip", 
    "PetSystemEvent", 
    "R", 
    "ViewComponent", 
    "_Tooltips", 
    "absolute_import", 
    "backport", 
    "createSimpleTooltip", 
    "dependency", 
    "g_eventBus"
  ]
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.EVENT_NAME_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.INVALID_EVENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.INVALID_PET_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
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

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.addPetDev

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "synergyPoints", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.buyPet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.canInteractInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.changePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.checkBonusCapsForPetBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.commandSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getActiveEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getActivePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getAvailableBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getAvailableNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetEventConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetIDInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetSynergyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetsPromoConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getUnlockedAndPromoPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getUnlockedPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.haveActivePromotion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isFirstClickEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isInEventFullscreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isInStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isPetInHangarPromoting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.onStorageEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.onStorageExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.petInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.petProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.selectActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.selectPetName

- Kind: method
- Signature: (self, petID, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "petID", 
      "nameID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.selectPetStateBehavior

- Kind: method
- Signature: (self, stateBehavior)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateBehavior"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.sendFirstClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.showEventView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFullScreen"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.storageProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetHangarObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "PET", 
    "STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getActivePetID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_item_helper.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getCurrentNameId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petId"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/pet_item_helper.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getDefaultNameId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petId"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/pet_item_helper.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getIsDefaultNameLocked

- Kind: method
- Signature: (cls, petId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_item_helper.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getPetBreed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petId"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/pet_item_helper.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getPetName

- Kind: method
- Signature: (cls, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nameID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_item_helper.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getPetType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petId"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/pet_item_helper.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getPetsConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_item_helper.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectHoverEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HOVER_IN", 
    "HOVER_OUT"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getIs3dObjectTooltipVisible", 
    "getIsStorageTooltipVisible", 
    "setIs3dObjectTooltipVisible", 
    "setIsStorageTooltipVisible"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/pet_object_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel.getIs3dObjectTooltipVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/pet_object_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel.getIsStorageTooltipVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/pet_object_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel.setIs3dObjectTooltipVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/pet_object_tooltip_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel.setIsStorageTooltipVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/pet_object_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PetObjectTooltipPresenter__getTooltipToShow", 
    "_PetObjectTooltipPresenter__onHoverInEvent", 
    "_PetObjectTooltipPresenter__onHoverOutEvent", 
    "_PetObjectTooltipPresenter__petController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getListeners", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._PetObjectTooltipPresenter__getTooltipToShow

- Kind: method
- Signature: (self, hoveredObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hoveredObj"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverInEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverOutEvent

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStateBehavior

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/tooltips/pet_storage_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetSystemEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_SEEN_SYNERGY_LEVEL_UPDATED", 
    "MEDAL_ANIMATION_SHOW", 
    "PET_OBJECT_PRESENTER_CLOSING", 
    "PET_OBJECT_PRESENTER_LOADING", 
    "PET_SEQUENCE", 
    "SEEN_IN_STORAGE_PET_IDS_UPDATED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter._Tooltips

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EVENT", 
    "NONE", 
    "STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.createSimpleTooltip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "parent", 
      "event", 
      "header", 
      "body"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/tooltips/simple_tooltip.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.buyPet (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.changePet (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.showEventView (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.commandSender (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.petProxy (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.requester (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.IPetSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetHangarObject — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getActivePetID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getCurrentNameId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getDefaultNameId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getIsDefaultNameLocked (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getPetBreed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getPetName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getPetType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectHoverEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel.getIs3dObjectTooltipVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel.getIsStorageTooltipVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel.setIs3dObjectTooltipVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel.setIsStorageTooltipVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._PetObjectTooltipPresenter__getTooltipToShow (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverInEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverOutEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetObjectTooltipPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStateBehavior — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetStorageTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.PetSystemEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter._Tooltips — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.pet_object_tooltip_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:17Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 97 relationships.
