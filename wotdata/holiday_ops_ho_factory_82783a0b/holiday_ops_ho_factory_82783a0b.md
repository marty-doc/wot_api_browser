# holiday_ops.ho_factory runtime API

- Module: holiday_ops.ho_factory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:32Z
- Symbols: 136
- Resources: 0

## Runtime symbols

### holiday_ops.ho_factory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CommandsProcessor", 
    "CurrentHOConstants", 
    "HORequester", 
    "HolidayOpsController", 
    "HolidayOpsFactory", 
    "IFestivityFactory", 
    "absolute_import"
  ]
}

### holiday_ops.ho_factory.CommandsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "addResource", 
    "addToys", 
    "applyVariadicDiscount", 
    "buyCelebrityQuest", 
    "buyMarketplaceItem", 
    "buyMasteryReward", 
    "buyNyCoins", 
    "buyObjectLevel", 
    "buySack", 
    "chooseXPBonus", 
    "collectResources", 
    "convertResources", 
    "getNYPiggyBankRewards", 
    "hangToy", 
    "sendSeen", 
    "setHangarName"
  ], 
  "bases": [
    "festivity.base.BaseFestivityProcessor"
  ]
}

### holiday_ops.ho_factory.CommandsProcessor.addResource

- Kind: method
- Signature: (self, count, resType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "count", 
      "resType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.CommandsProcessor.addToys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toysDict"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.CommandsProcessor.applyVariadicDiscount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "goodiesID", 
      "discountID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.CommandsProcessor.buyCelebrityQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "guestName", 
      "questIndex", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.CommandsProcessor.buyMarketplaceItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "categoryID", 
      "itemID", 
      "resourceID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.CommandsProcessor.buyMasteryReward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.CommandsProcessor.buyNyCoins

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resourceID", 
      "amount", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.CommandsProcessor.buyObjectLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "objectName", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.CommandsProcessor.buySack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "level", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.CommandsProcessor.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.CommandsProcessor.collectResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.CommandsProcessor.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor", 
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
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.CommandsProcessor.getNYPiggyBankRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.CommandsProcessor.hangToy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "toyID", 
      "slotID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.CommandsProcessor.sendSeen

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.CommandsProcessor.setHangarName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "titleIndex", 
      "descriptionIndex", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.CurrentHOConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.ho_factory.HORequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_itemsCache", 
    "_preprocessValidData", 
    "_requestCache", 
    "dataKey", 
    "getAtmPoints", 
    "getChosenXPBonus", 
    "getHangarNameMask", 
    "getMaxLevel", 
    "getObjectsLevels", 
    "getPiggyBankActiveItemIndex", 
    "getPrevHOLevel", 
    "getResourceCollecting", 
    "getSelectedDiscounts", 
    "getSlotsData", 
    "getTokenCount", 
    "getToyCollection", 
    "getToys", 
    "getVehicleBonusChoices", 
    "isTokenReceived"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester"
  ]
}

### holiday_ops.ho_factory.HORequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HORequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HORequester.getAtmPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HORequester.getChosenXPBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HORequester.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HORequester.getMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HORequester.getObjectsLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HORequester.getPiggyBankActiveItemIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HORequester.getPrevHOLevel

- Kind: method
- Signature: (self, yearName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "yearName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HORequester.getResourceCollecting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HORequester.getSelectedDiscounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HORequester.getSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HORequester.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HORequester.getToyCollection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HORequester.getToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HORequester.getVehicleBonusChoices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HORequester.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HORequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/requester.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 96, 
  "attribute_names": [
    "_HolidayOpsController__clear", 
    "_HolidayOpsController__createLevels", 
    "_HolidayOpsController__disconnectLSM", 
    "_HolidayOpsController__eventsDataUpdate", 
    "_HolidayOpsController__getCurrentToys", 
    "_HolidayOpsController__getDefaultEnvironmentState", 
    "_HolidayOpsController__getEventState", 
    "_HolidayOpsController__hangarSpace", 
    "_HolidayOpsController__heroTankController", 
    "_HolidayOpsController__onClientUpdated", 
    "_HolidayOpsController__onEventsDataChanged", 
    "_HolidayOpsController__onFriendHangarEnter", 
    "_HolidayOpsController__onFriendHangarExit", 
    "_HolidayOpsController__onServerSettingsChanged", 
    "_HolidayOpsController__onSpaceRefresh", 
    "_HolidayOpsController__onSwitchView", 
    "_HolidayOpsController__platoonController", 
    "_HolidayOpsController__restorePlayerState", 
    "_HolidayOpsController__setState", 
    "_HolidayOpsController__showSystemMessage", 
    "_HolidayOpsController__storePlayerState", 
    "_HolidayOpsController__updateFriendHangar", 
    "_eventsCache", 
    "_friendService", 
    "_itemsCache", 
    "_onLoadingMilestoneReached", 
    "_systemMessages", 
    "addResource", 
    "addToys", 
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "fini", 
    "getAllCollectedToysId", 
    "getAllToysDescrsByType", 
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
    "hangToys", 
    "init", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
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
    "surpriseBannerHelper", 
    "switchEnvironmentState"
  ], 
  "bases": [
    "holiday_ops.skeletons.game_control.IHolidayOpsController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__createLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 578, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__disconnectLSM

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__eventsDataUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__getCurrentToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__getDefaultEnvironmentState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__getEventState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onEventsDataChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onFriendHangarEnter

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onFriendHangarExit

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onSpaceRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onSwitchView

- Kind: method
- Signature: (menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__restorePlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__showSystemMessage

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__storePlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__updateFriendHangar

- Kind: method
- Signature: (self, isInFriend)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInFriend"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController._onLoadingMilestoneReached

- Kind: method
- Signature: (milestoneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "milestoneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.addResource

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "type_", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1000"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.addToys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toysDict"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

### holiday_ops.ho_factory.HolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

### holiday_ops.ho_factory.HolidayOpsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getAllToysDescrsByType

- Kind: method
- Signature: (toyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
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

### holiday_ops.ho_factory.HolidayOpsController.hangToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

### holiday_ops.ho_factory.HolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

### holiday_ops.ho_factory.HolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

### holiday_ops.ho_factory.HolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

### holiday_ops.ho_factory.HolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTriggered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.setLastViewedTab

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "menuName", 
      "tabName", 
      "isReset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

### holiday_ops.ho_factory.HolidayOpsController.switchEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getController", 
    "getDataSyncKey", 
    "getProcessor", 
    "getRequester"
  ], 
  "bases": [
    "skeletons.festivity_factory.IFestivityFactory"
  ]
}

### holiday_ops.ho_factory.HolidayOpsFactory.getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/ho_factory.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsFactory.getDataSyncKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/ho_factory.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsFactory.getProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/ho_factory.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.HolidayOpsFactory.getRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/ho_factory.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.IFestivityFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getController", 
    "getProcessor", 
    "getRequester"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.ho_factory.IFestivityFactory.getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.IFestivityFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/festivity_factory.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.IFestivityFactory.getProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.IFestivityFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/festivity_factory.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ho_factory.IFestivityFactory.getRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ho_factory.IFestivityFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/festivity_factory.py", 
    "first_line": 2, 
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

- holiday_ops.ho_factory.CommandsProcessor — DECLARES_METHOD → holiday_ops.ho_factory.CommandsProcessor.addResource (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor — DECLARES_METHOD → holiday_ops.ho_factory.CommandsProcessor.addToys (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor — DECLARES_METHOD → holiday_ops.ho_factory.CommandsProcessor.applyVariadicDiscount (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor — DECLARES_METHOD → holiday_ops.ho_factory.CommandsProcessor.buyCelebrityQuest (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor — DECLARES_METHOD → holiday_ops.ho_factory.CommandsProcessor.buyMarketplaceItem (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor — DECLARES_METHOD → holiday_ops.ho_factory.CommandsProcessor.buyMasteryReward (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor — DECLARES_METHOD → holiday_ops.ho_factory.CommandsProcessor.buyNyCoins (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor — DECLARES_METHOD → holiday_ops.ho_factory.CommandsProcessor.buyObjectLevel (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor — DECLARES_METHOD → holiday_ops.ho_factory.CommandsProcessor.buySack (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor — DECLARES_METHOD → holiday_ops.ho_factory.CommandsProcessor.chooseXPBonus (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor — DECLARES_METHOD → holiday_ops.ho_factory.CommandsProcessor.collectResources (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor — DECLARES_METHOD → holiday_ops.ho_factory.CommandsProcessor.convertResources (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor — DECLARES_METHOD → holiday_ops.ho_factory.CommandsProcessor.getNYPiggyBankRewards (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor — DECLARES_METHOD → holiday_ops.ho_factory.CommandsProcessor.hangToy (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor — DECLARES_METHOD → holiday_ops.ho_factory.CommandsProcessor.sendSeen (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor — DECLARES_METHOD → holiday_ops.ho_factory.CommandsProcessor.setHangarName (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor — INHERITS → festivity.base.BaseFestivityProcessor (Runtime class __bases__)
- holiday_ops.ho_factory.CurrentHOConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester._preprocessValidData (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester._requestCache (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester.getAtmPoints (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester.getChosenXPBonus (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester.getHangarNameMask (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester.getMaxLevel (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester.getObjectsLevels (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester.getPiggyBankActiveItemIndex (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester.getPrevHOLevel (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester.getResourceCollecting (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester.getSelectedDiscounts (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester.getSlotsData (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester.getTokenCount (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester.getToyCollection (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester.getToys (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester.getVehicleBonusChoices (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — DECLARES_METHOD → holiday_ops.ho_factory.HORequester.isTokenReceived (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__clear (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__createLevels (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__disconnectLSM (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__eventsDataUpdate (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__getCurrentToys (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__getDefaultEnvironmentState (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__getEventState (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onClientUpdated (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onEventsDataChanged (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onFriendHangarEnter (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onFriendHangarExit (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onSpaceRefresh (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onSwitchView (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__restorePlayerState (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__setState (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__showSystemMessage (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__storePlayerState (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__updateFriendHangar (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController._onLoadingMilestoneReached (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.addResource (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.addToys (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.fini (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getAllToysDescrsByType (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.hangToys (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.init (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.onDisconnected (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.onLobbyInited (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.onLobbyStarted (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsController.switchEnvironmentState (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_PROPERTY → holiday_ops.ho_factory.HolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_PROPERTY → holiday_ops.ho_factory.HolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_PROPERTY → holiday_ops.ho_factory.HolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_PROPERTY → holiday_ops.ho_factory.HolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_PROPERTY → holiday_ops.ho_factory.HolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_PROPERTY → holiday_ops.ho_factory.HolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.ho_factory.HolidayOpsController — DECLARES_PROPERTY → holiday_ops.ho_factory.HolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.ho_factory.HolidayOpsController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.ho_factory.HolidayOpsController — INHERITS → holiday_ops.skeletons.game_control.IHolidayOpsController (Runtime class __bases__)
- holiday_ops.ho_factory.HolidayOpsFactory — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsFactory.getController (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsFactory — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsFactory.getDataSyncKey (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsFactory — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsFactory.getProcessor (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsFactory — DECLARES_METHOD → holiday_ops.ho_factory.HolidayOpsFactory.getRequester (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsFactory — INHERITS → skeletons.festivity_factory.IFestivityFactory (Runtime class __bases__)
- holiday_ops.ho_factory.IFestivityFactory — DECLARES_METHOD → holiday_ops.ho_factory.IFestivityFactory.getController (Runtime class dictionary)
- holiday_ops.ho_factory.IFestivityFactory — DECLARES_METHOD → holiday_ops.ho_factory.IFestivityFactory.getProcessor (Runtime class dictionary)
- holiday_ops.ho_factory.IFestivityFactory — DECLARES_METHOD → holiday_ops.ho_factory.IFestivityFactory.getRequester (Runtime class dictionary)
- holiday_ops.ho_factory.IFestivityFactory — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:32Z | runtime_introspection | Read-only REPL inventory: 136 symbols and 136 relationships.
