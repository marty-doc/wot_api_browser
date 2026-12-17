# holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter runtime API

- Module: holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:30Z
- Symbols: 150
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "HOObjects", 
    "IHolidayOpsController", 
    "IPetSystemController", 
    "PetPromoInfoModel", 
    "PetPromoInfoPresenter", 
    "PetsBonus", 
    "PromotionModel", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "first", 
    "getLastMasteryQuest", 
    "showHOMasteryProgressioDialog", 
    "showHolidayOpsMainView"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.HOObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initialResourceID", 
      "receivedResourceID", 
      "initialValue", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTriggered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "menuName", 
      "tabName", 
      "isReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController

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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.addPetDev

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.buyPet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.canInteractInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.changePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.checkBonusCapsForPetBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.commandSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getActiveEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getActivePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getAvailableBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getAvailableNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetEventConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetIDInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetSynergyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetsPromoConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getUnlockedAndPromoPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getUnlockedPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.haveActivePromotion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isFirstClickEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isInEventFullscreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isInStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isPetInHangarPromoting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.onStorageEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.onStorageExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.petInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.petProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.selectActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.selectPetName

- Kind: method
- Signature: (self, petID, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.selectPetStateBehavior

- Kind: method
- Signature: (self, stateBehavior)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.sendFirstClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.showEventView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.storageProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "onChallengeSelect", 
    "onPurchaseSelect"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/pet_promo_info_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PetPromoInfoPresenter__fillModel", 
    "_PetPromoInfoPresenter__hoController", 
    "_PetPromoInfoPresenter__isEqualIDs", 
    "_PetPromoInfoPresenter__onChallengeSelect", 
    "_PetPromoInfoPresenter__onPurchase", 
    "_PetPromoInfoPresenter__petController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "getPathToPlugin", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._PetPromoInfoPresenter__fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/pet_promo_info_presenter.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._PetPromoInfoPresenter__isEqualIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/pet_promo_info_presenter.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._PetPromoInfoPresenter__onChallengeSelect

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/pet_promo_info_presenter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._PetPromoInfoPresenter__onPurchase

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/pet_promo_info_presenter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/pet_promo_info_presenter.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/pet_promo_info_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter.getPathToPlugin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/pet_promo_info_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getIsChallengeButtonEnabled", 
    "getIsPromotionEnabled", 
    "getIsPurchaseButtonEnabled", 
    "getPromotionBonuses", 
    "getPromotionBonusesType", 
    "getPromotionPluginPath", 
    "onChallengeSelect", 
    "onPurchaseSelect", 
    "setIsChallengeButtonEnabled", 
    "setIsPromotionEnabled", 
    "setIsPurchaseButtonEnabled", 
    "setPromotionBonuses", 
    "setPromotionPluginPath"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/promotion_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getIsChallengeButtonEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/promotion_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getIsPromotionEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/promotion_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getIsPurchaseButtonEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/promotion_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getPromotionBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/promotion_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getPromotionBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/promotion_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getPromotionPluginPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/promotion_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setIsChallengeButtonEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/promotion_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setIsPromotionEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/promotion_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setIsPurchaseButtonEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/promotion_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setPromotionBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/promotion_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setPromotionPluginPath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/promotion_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent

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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.getLastMasteryQuest

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/challenge/helper.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.showHOMasteryProgressioDialog

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "parent"
    ], 
    "code_flags": 16463, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/shared/event_dispatcher.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.showHolidayOpsMainView

- Kind: function
- Signature: (objectName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "objectName"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/shared/event_dispatcher.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.HOObjects — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.addPetDev (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.addSynergyDev (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.buyPet (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.changePet (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getActiveEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getActivePet (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getAvailableNames (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getBonusConfig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetsConfig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getStateBehavior (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.onStorageEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.onStorageExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.selectActivePet (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.selectPetName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.sendFirstClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.showEventView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.commandSender (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isInStorage (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.petInHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.petProxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.storageProxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._PetPromoInfoPresenter__fillModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._PetPromoInfoPresenter__isEqualIDs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._PetPromoInfoPresenter__onChallengeSelect (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._PetPromoInfoPresenter__onPurchase (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter.getPathToPlugin (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getIsChallengeButtonEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getIsPromotionEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getIsPurchaseButtonEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getPromotionBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getPromotionBonusesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getPromotionPluginPath (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setIsChallengeButtonEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setIsPromotionEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setIsPurchaseButtonEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setPromotionBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setPromotionPluginPath (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:30Z | runtime_introspection | Read-only REPL inventory: 150 symbols and 146 relationships.
