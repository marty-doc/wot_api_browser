# holiday_ops.gui.game_control.ho_pet_controller runtime API

- Module: holiday_ops.gui.game_control.ho_pet_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:54Z
- Symbols: 97
- Resources: 0

## Runtime symbols

### holiday_ops.gui.game_control.ho_pet_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HOPetController", 
    "HOStoragePrefabProxy", 
    "IFriendServiceController", 
    "PetSystemController", 
    "StoragePrefabProxy", 
    "StorageStaticTrigger", 
    "absolute_import", 
    "dependency"
  ]
}

### holiday_ops.gui.game_control.ho_pet_controller.HOPetController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_HOPetController__friendService", 
    "_HOPetController__onFriendHangarUpdated", 
    "_addListeners", 
    "_removeListeners", 
    "getPetIDInHangar"
  ], 
  "bases": [
    "gui.pet_system.pet_controller.PetSystemController"
  ]
}

### holiday_ops.gui.game_control.ho_pet_controller.HOPetController._HOPetController__onFriendHangarUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.HOPetController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_pet_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.HOPetController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.HOPetController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_pet_controller.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.HOPetController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.HOPetController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_pet_controller.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.HOPetController.getPetIDInHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.HOPetController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_pet_controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.HOStoragePrefabProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_HOStoragePrefabProxy__friendService", 
    "storageStaticTrigger"
  ], 
  "bases": [
    "gui.pet_system.pet_animation_helper.StoragePrefabProxy"
  ]
}

### holiday_ops.gui.game_control.ho_pet_controller.HOStoragePrefabProxy.storageStaticTrigger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.HOStoragePrefabProxy"
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "_OPEN_EVENT_COOLDOWN", 
    "_PetSystemController__cameraIdle", 
    "_PetSystemController__getRandomPromoPetID", 
    "_PetSystemController__hangarGuiCtrl", 
    "_PetSystemController__hangarLoadingController", 
    "_PetSystemController__onClientUpdated", 
    "_PetSystemController__onPetObjectPresenterClosing", 
    "_PetSystemController__onPetObjectPresenterLoading", 
    "_PetSystemController__onServerSettingsChanged", 
    "_PetSystemController__openEvent", 
    "_PetSystemController__playSound", 
    "_PetSystemController__showMedalAnimation", 
    "_addListeners", 
    "_onHangarLoadedAfterLogin", 
    "_removeListeners", 
    "activateEvent", 
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "fadeManager", 
    "fini", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getCurrentName", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getSystemConfig", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "handleChat", 
    "hangarSpace", 
    "haveActivePromotion", 
    "init", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "itemsCache", 
    "lobbyContext", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onStorageEntered", 
    "onStorageExited", 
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
    "gui.prb_control.entities.listener.IGlobalListener", 
    "skeletons.gui.pet_system.IPetSystemController"
  ]
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__cameraIdle

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__getRandomPromoPetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__onPetObjectPresenterClosing

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__onPetObjectPresenterLoading

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__openEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__playSound

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__showMedalAnimation

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._onHangarLoadedAfterLogin

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.activateEvent

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.addPetDev

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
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
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.buyPet

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.canInteractInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.changePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.checkBonusCapsForPetBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.commandSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getActiveEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getActivePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getAvailableBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getAvailableNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getBonusConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getCurrentName

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getGeneralConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetEventConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetIDInHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetSynergyConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetsConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetsPromoConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getSystemConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getUnlockedAndPromoPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getUnlockedPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.handleChat

- Kind: method
- Signature: (self, *ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.haveActivePromotion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isFirstClickEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isInEventFullscreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isInStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isPetInHangarPromoting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onStorageEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onStorageExited

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.petInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.petProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.selectActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.selectPetName

- Kind: method
- Signature: (self, petID, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "petID", 
      "nameID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.selectPetStateBehavior

- Kind: method
- Signature: (self, stateBehavior)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateBehavior"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.sendFirstClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.showEventView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController", 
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
    "filename": "scripts/client/gui/pet_system/pet_controller.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.storageProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.PetSystemController"
}

### holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "onServerSettingsChanged", 
    "setStorageStaticTrigger", 
    "storageStaticTrigger", 
    "updateClientDiff"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.onServerSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.setStorageStaticTrigger

- Kind: method
- Signature: (self, staticTrigger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "staticTrigger"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.storageStaticTrigger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy"
}

### holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.updateClientDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_pet_controller.StorageStaticTrigger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DISABLED", 
    "EMPTY", 
    "IDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.game_control.ho_pet_controller.HOPetController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.HOPetController._HOPetController__onFriendHangarUpdated (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.HOPetController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.HOPetController._addListeners (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.HOPetController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.HOPetController._removeListeners (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.HOPetController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.HOPetController.getPetIDInHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.HOPetController — INHERITS → gui.pet_system.pet_controller.PetSystemController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_pet_controller.HOStoragePrefabProxy — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.HOStoragePrefabProxy.storageStaticTrigger (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.HOStoragePrefabProxy — INHERITS → gui.pet_system.pet_animation_helper.StoragePrefabProxy (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__cameraIdle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__getRandomPromoPetID (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__onClientUpdated (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__onPetObjectPresenterClosing (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__onPetObjectPresenterLoading (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__openEvent (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__playSound (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._PetSystemController__showMedalAnimation (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._addListeners (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._onHangarLoadedAfterLogin (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController._removeListeners (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.activateEvent (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.addPetDev (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.addSynergyDev (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.buyPet (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.changePet (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getActiveEvent (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getActivePet (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getAvailableBonuses (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getAvailableNames (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getBonusConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getCurrentName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getGeneralConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetEventConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetIDInHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetSynergyConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetsConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getPetsPromoConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getStateBehavior (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getSystemConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.getUnlockedPets (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.handleChat (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.haveActivePromotion (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isFirstClickEnable (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onAccountBecomeNonPlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onStorageEntered (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.onStorageExited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.selectActivePet (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.selectPetName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.selectPetStateBehavior (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.sendFirstClick (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.showEventView (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.canInteractInHangar (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.commandSender (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isEnabled (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isInEventFullscreen (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.isInStorage (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.petInHangar (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.petProxy (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.requester (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.PetSystemController.storageProxy (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_pet_controller.PetSystemController — INHERITS → skeletons.gui.pet_system.IPetSystemController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.setStorageStaticTrigger (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy — DECLARES_METHOD → holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.updateClientDiff (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy.storageStaticTrigger (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_pet_controller.StoragePrefabProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_pet_controller.StorageStaticTrigger — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_pet_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:54Z | runtime_introspection | Read-only REPL inventory: 97 symbols and 98 relationships.
