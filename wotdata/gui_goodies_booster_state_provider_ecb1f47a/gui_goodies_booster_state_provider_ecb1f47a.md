# gui.goodies.booster_state_provider runtime API

- Module: gui.goodies.booster_state_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:31Z
- Symbols: 138
- Resources: 0

## Runtime symbols

### gui.goodies.booster_state_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "Booster", 
    "BoosterStateProvider", 
    "Event", 
    "GOODIE_STATE", 
    "GOODIE_TARGET_TYPE", 
    "GOODIE_VARIETY", 
    "GoodieVariable", 
    "IBoostersStateProvider", 
    "Money", 
    "Notifiable", 
    "PR2BoosterIDs", 
    "REQ_CRITERIA", 
    "SimpleNotifier", 
    "_NamedGoodieData", 
    "_logger", 
    "getServerTimeDiffInLocal", 
    "logging", 
    "typing"
  ]
}

### gui.goodies.booster_state_provider.Booster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_Booster__buildPrice", 
    "_Booster__epicController", 
    "_Booster__getActiveBoosterTypes", 
    "_Booster__getActiveBoostersByCategory", 
    "_Booster__getActiveResources", 
    "_Booster__readyForEvent", 
    "_isEnoughMoney", 
    "buyPrices", 
    "category", 
    "getBonusDescription", 
    "getBuyPrice", 
    "getDescription", 
    "getExpiryDate", 
    "getExpiryDateStr", 
    "getIsAttainable", 
    "getQualityIcon", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortLeftTimeStr", 
    "getTypeAsString", 
    "inCooldown", 
    "isAvailable", 
    "isEventBooster", 
    "isHidden", 
    "isReadyToActivate", 
    "isReadyToUpdate", 
    "isReadyToUse", 
    "kpi", 
    "longDescriptionSpecial", 
    "mayPurchase", 
    "quality", 
    "sellPrices", 
    "shortDescriptionSpecial"
  ], 
  "bases": [
    "gui.goodies.goodie_items.BoosterUICommon"
  ]
}

### gui.goodies.booster_state_provider.Booster._Booster__buildPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster._Booster__getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster._Booster__getActiveBoostersByCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster._Booster__getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster._Booster__readyForEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster._isEnoughMoney

- Kind: method
- Signature: (cls, prices, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prices", 
      "money"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

### gui.goodies.booster_state_provider.Booster.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

### gui.goodies.booster_state_provider.Booster.getBonusDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valueFormatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preferred"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster.getDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valueFormatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster.getExpiryDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster.getExpiryDateStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster.getIsAttainable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster.getQualityIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preferred"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster.getShortLeftTimeStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster.getTypeAsString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster.inCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

### gui.goodies.booster_state_provider.Booster.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

### gui.goodies.booster_state_provider.Booster.isEventBooster

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

### gui.goodies.booster_state_provider.Booster.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

### gui.goodies.booster_state_provider.Booster.isReadyToActivate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

### gui.goodies.booster_state_provider.Booster.isReadyToUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

### gui.goodies.booster_state_provider.Booster.isReadyToUse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

### gui.goodies.booster_state_provider.Booster.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

### gui.goodies.booster_state_provider.Booster.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

### gui.goodies.booster_state_provider.Booster.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Booster.quality

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

### gui.goodies.booster_state_provider.Booster.sellPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

### gui.goodies.booster_state_provider.Booster.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

### gui.goodies.booster_state_provider.BoosterStateProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_filterOutExpired", 
    "_timeTillNextNotification", 
    "addBooster", 
    "buildCache", 
    "clear", 
    "fini", 
    "getActiveBoosterTypes", 
    "getActiveResources", 
    "getBooster", 
    "getBoosterPriceData", 
    "getBoosters", 
    "getClanReserves", 
    "haveBooster", 
    "isBoosterHiddenInShop", 
    "onAvatarBecomeNonPlayer", 
    "onAvatarBecomePlayer", 
    "personalGoodies"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.goodies.booster_state_provider.BoosterStateProvider._filterOutExpired

- Kind: method
- Signature: (self, stateInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.BoosterStateProvider._timeTillNextNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.BoosterStateProvider.addBooster

- Kind: method
- Signature: (self, bID, booster, stateInfo, resourceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "bID", 
      "booster", 
      "stateInfo", 
      "resourceData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.BoosterStateProvider.buildCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.BoosterStateProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.BoosterStateProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.BoosterStateProvider.getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.BoosterStateProvider.getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.BoosterStateProvider.getBooster

- Kind: method
- Signature: (self, boosterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.BoosterStateProvider.getBoosterPriceData

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.BoosterStateProvider.getBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.BoosterStateProvider.getClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.BoosterStateProvider.haveBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.BoosterStateProvider.isBoosterHiddenInShop

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.BoosterStateProvider.onAvatarBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.BoosterStateProvider.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.BoosterStateProvider.personalGoodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

### gui.goodies.booster_state_provider.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.goodies.booster_state_provider.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.GOODIE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "USED"
  ], 
  "bases": []
}

### gui.goodies.booster_state_provider.GOODIE_TARGET_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "EPIC_POST_BATTLE", 
    "ON_BUY_GOLD_TANKMEN", 
    "ON_BUY_PET", 
    "ON_BUY_PREMIUM", 
    "ON_BUY_SLOT", 
    "ON_BUY_VEHICLE", 
    "ON_DEMOUNT_OPTIONAL_DEVICE", 
    "ON_DROP_SKILL", 
    "ON_EPIC_META", 
    "ON_POST_BATTLE", 
    "XP_TRANSFER"
  ], 
  "bases": []
}

### gui.goodies.booster_state_provider.GOODIE_VARIETY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BOOSTER", 
    "BOOSTER_NAME", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KIT_NAME", 
    "DISCOUNT", 
    "DISCOUNT_LIKE", 
    "DISCOUNT_NAME", 
    "MENTORING_LICENSE", 
    "MENTORING_LICENSE_NAME", 
    "NAME_TO_ID", 
    "RECERTIFICATION_FORM", 
    "RECERTIFICATION_FORM_NAME"
  ], 
  "bases": []
}

### gui.goodies.booster_state_provider.GoodieVariable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GoodieVariable(state, finishTime, count, expirations)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "expirations", 
    "finishTime", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.goodies.booster_state_provider.GoodieVariable._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.GoodieVariable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.GoodieVariable._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GoodieVariable object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.GoodieVariable", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.GoodieVariable._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GoodieVariable object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.GoodieVariable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.goodies.booster_state_provider.GoodieVariable.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.GoodieVariable"
}

### gui.goodies.booster_state_provider.GoodieVariable.expirations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.GoodieVariable"
}

### gui.goodies.booster_state_provider.GoodieVariable.finishTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.GoodieVariable"
}

### gui.goodies.booster_state_provider.GoodieVariable.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.GoodieVariable"
}

### gui.goodies.booster_state_provider.IBoostersStateProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getActiveBoosterTypes", 
    "getActiveResources", 
    "getBooster", 
    "getBoosterPriceData", 
    "getBoosters", 
    "getClanReserves", 
    "haveBooster", 
    "isBoosterHiddenInShop", 
    "personalGoodies"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.goodies.booster_state_provider.IBoostersStateProvider.getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.IBoostersStateProvider.getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.IBoostersStateProvider.getBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.IBoostersStateProvider.getBoosterPriceData

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.IBoostersStateProvider.getBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.IBoostersStateProvider.getClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.IBoostersStateProvider.haveBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.IBoostersStateProvider.isBoosterHiddenInShop

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.IBoostersStateProvider.personalGoodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider"
}

### gui.goodies.booster_state_provider.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.goodies.booster_state_provider.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "function", 
      "other"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.goodies.booster_state_provider.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "values", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

### gui.goodies.booster_state_provider.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

### gui.goodies.booster_state_provider.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

### gui.goodies.booster_state_provider.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

### gui.goodies.booster_state_provider.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

### gui.goodies.booster_state_provider.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

### gui.goodies.booster_state_provider.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "rate", 
      "default", 
      "useDiscounts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

### gui.goodies.booster_state_provider.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "moneyTuple"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "values"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.goodies.booster_state_provider.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.PR2BoosterIDs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ADVANCED_ITEMS", 
    "ALL_EXPIRABLE_ITEMS", 
    "ALL_ITEMS", 
    "ALL_NON_EXPIRABLE_ITEMS", 
    "CRED", 
    "CRED_DEF", 
    "EXPIRABLE_ADVANCED_ITEMS", 
    "EXPIRABLE_STANDARD_ITEMS", 
    "EXPR_CRED_DEF_14D", 
    "EXPR_CRED_DEF_28D", 
    "EXPR_CRED_DEF_7D", 
    "EXPR_XP_14D", 
    "EXPR_XP_28D", 
    "EXPR_XP_7D", 
    "EXPR_XP_CREW_FREE_14D", 
    "EXPR_XP_CREW_FREE_28D", 
    "EXPR_XP_CREW_FREE_7D", 
    "EXPR_XP_CREW_FREE_DEF_14D", 
    "EXPR_XP_CREW_FREE_DEF_28D", 
    "EXPR_XP_CREW_FREE_DEF_7D", 
    "EXPR_XP_DEF_14D", 
    "EXPR_XP_DEF_28D", 
    "EXPR_XP_DEF_7D", 
    "STANDARD_ITEMS", 
    "XP", 
    "XP_CREW_FREE", 
    "XP_CREW_FREE_DEF", 
    "XP_DEF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.goodies.booster_state_provider.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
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

### gui.goodies.booster_state_provider.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.goodies.booster_state_provider.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider._NamedGoodieData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getTargetValue"
  ], 
  "bases": [
    "goodies.goodie_helpers.GoodieData"
  ]
}

### gui.goodies.booster_state_provider._NamedGoodieData.getTargetValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.booster_state_provider._NamedGoodieData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.booster_state_provider._logger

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

### gui.goodies.booster_state_provider.getServerTimeDiffInLocal

- Kind: function
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 178, 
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

- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.BoosterStateProvider._filterOutExpired (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.BoosterStateProvider._timeTillNextNotification (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.BoosterStateProvider.addBooster (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.BoosterStateProvider.buildCache (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.BoosterStateProvider.clear (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.BoosterStateProvider.fini (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.BoosterStateProvider.getActiveBoosterTypes (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.BoosterStateProvider.getActiveResources (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.BoosterStateProvider.getBooster (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.BoosterStateProvider.getBoosterPriceData (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.BoosterStateProvider.getBoosters (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.BoosterStateProvider.getClanReserves (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.BoosterStateProvider.haveBooster (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.BoosterStateProvider.isBoosterHiddenInShop (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.BoosterStateProvider.onAvatarBecomeNonPlayer (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.BoosterStateProvider.onAvatarBecomePlayer (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider — DECLARES_PROPERTY → gui.goodies.booster_state_provider.BoosterStateProvider.personalGoodies (Runtime property descriptor)
- gui.goodies.booster_state_provider.BoosterStateProvider — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster._Booster__buildPrice (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster._Booster__getActiveBoosterTypes (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster._Booster__getActiveBoostersByCategory (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster._Booster__getActiveResources (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster._Booster__readyForEvent (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster._isEnoughMoney (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster.getBonusDescription (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster.getBuyPrice (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster.getDescription (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster.getExpiryDate (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster.getExpiryDateStr (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster.getIsAttainable (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster.getQualityIcon (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster.getSellPrice (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster.getShopIcon (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster.getShortLeftTimeStr (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster.getTypeAsString (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_METHOD → gui.goodies.booster_state_provider.Booster.mayPurchase (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Booster.buyPrices (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Booster.category (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Booster.inCooldown (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Booster.isAvailable (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Booster.isEventBooster (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Booster.isHidden (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Booster.isReadyToActivate (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Booster.isReadyToUpdate (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Booster.isReadyToUse (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Booster.kpi (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Booster.longDescriptionSpecial (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Booster.quality (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Booster.sellPrices (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Booster.shortDescriptionSpecial (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster — INHERITS → gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- gui.goodies.booster_state_provider.Event — DECLARES_METHOD → gui.goodies.booster_state_provider.Event.clear (Runtime class dictionary)
- gui.goodies.booster_state_provider.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.goodies.booster_state_provider.GoodieVariable — DECLARES_METHOD → gui.goodies.booster_state_provider.GoodieVariable._asdict (Runtime class dictionary)
- gui.goodies.booster_state_provider.GoodieVariable — DECLARES_METHOD → gui.goodies.booster_state_provider.GoodieVariable._make (Runtime class dictionary)
- gui.goodies.booster_state_provider.GoodieVariable — DECLARES_METHOD → gui.goodies.booster_state_provider.GoodieVariable._replace (Runtime class dictionary)
- gui.goodies.booster_state_provider.GoodieVariable — DECLARES_PROPERTY → gui.goodies.booster_state_provider.GoodieVariable.count (Runtime property descriptor)
- gui.goodies.booster_state_provider.GoodieVariable — DECLARES_PROPERTY → gui.goodies.booster_state_provider.GoodieVariable.expirations (Runtime property descriptor)
- gui.goodies.booster_state_provider.GoodieVariable — DECLARES_PROPERTY → gui.goodies.booster_state_provider.GoodieVariable.finishTime (Runtime property descriptor)
- gui.goodies.booster_state_provider.GoodieVariable — DECLARES_PROPERTY → gui.goodies.booster_state_provider.GoodieVariable.state (Runtime property descriptor)
- gui.goodies.booster_state_provider.GoodieVariable — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.goodies.booster_state_provider.IBoostersStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.IBoostersStateProvider.getActiveBoosterTypes (Runtime class dictionary)
- gui.goodies.booster_state_provider.IBoostersStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.IBoostersStateProvider.getActiveResources (Runtime class dictionary)
- gui.goodies.booster_state_provider.IBoostersStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.IBoostersStateProvider.getBooster (Runtime class dictionary)
- gui.goodies.booster_state_provider.IBoostersStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.IBoostersStateProvider.getBoosterPriceData (Runtime class dictionary)
- gui.goodies.booster_state_provider.IBoostersStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.IBoostersStateProvider.getBoosters (Runtime class dictionary)
- gui.goodies.booster_state_provider.IBoostersStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.IBoostersStateProvider.getClanReserves (Runtime class dictionary)
- gui.goodies.booster_state_provider.IBoostersStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.IBoostersStateProvider.haveBooster (Runtime class dictionary)
- gui.goodies.booster_state_provider.IBoostersStateProvider — DECLARES_METHOD → gui.goodies.booster_state_provider.IBoostersStateProvider.isBoosterHiddenInShop (Runtime class dictionary)
- gui.goodies.booster_state_provider.IBoostersStateProvider — DECLARES_PROPERTY → gui.goodies.booster_state_provider.IBoostersStateProvider.personalGoodies (Runtime property descriptor)
- gui.goodies.booster_state_provider.IBoostersStateProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money._Money__convert (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money._copy (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money._setValue (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.apply (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.copy (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.exchange (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.extractMoneyDict (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.get (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.getCurrency (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.getNegative (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.getPositive (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.getSetCurrencies (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.getShortage (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.getSignValue (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.hasMoney (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.isCompound (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.isCurrencyDefined (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.isDefined (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.isSet (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.items (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.iterallitems (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.iteritems (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.makeFrom (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.makeMoney (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.replace (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.replaceAll (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.toAbs (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.toDict (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.toDictsList (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.toMoneyTuple (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.toNonNegative (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_METHOD → gui.goodies.booster_state_provider.Money.toSignDict (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Money.bpcoin (Runtime property descriptor)
- gui.goodies.booster_state_provider.Money — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Money.credits (Runtime property descriptor)
- gui.goodies.booster_state_provider.Money — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Money.crystal (Runtime property descriptor)
- gui.goodies.booster_state_provider.Money — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Money.currencies (Runtime property descriptor)
- gui.goodies.booster_state_provider.Money — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Money.equipCoin (Runtime property descriptor)
- gui.goodies.booster_state_provider.Money — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Money.eventCoin (Runtime property descriptor)
- gui.goodies.booster_state_provider.Money — DECLARES_PROPERTY → gui.goodies.booster_state_provider.Money.gold (Runtime property descriptor)
- gui.goodies.booster_state_provider.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.booster_state_provider.Notifiable — DECLARES_METHOD → gui.goodies.booster_state_provider.Notifiable.addNotificator (Runtime class dictionary)
- gui.goodies.booster_state_provider.Notifiable — DECLARES_METHOD → gui.goodies.booster_state_provider.Notifiable.addNotificators (Runtime class dictionary)
- gui.goodies.booster_state_provider.Notifiable — DECLARES_METHOD → gui.goodies.booster_state_provider.Notifiable.clearNotification (Runtime class dictionary)
- gui.goodies.booster_state_provider.Notifiable — DECLARES_METHOD → gui.goodies.booster_state_provider.Notifiable.startNotification (Runtime class dictionary)
- gui.goodies.booster_state_provider.Notifiable — DECLARES_METHOD → gui.goodies.booster_state_provider.Notifiable.stopNotification (Runtime class dictionary)
- gui.goodies.booster_state_provider.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.booster_state_provider.PR2BoosterIDs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.booster_state_provider.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.booster_state_provider.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.booster_state_provider.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.booster_state_provider.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.booster_state_provider.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.booster_state_provider.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.booster_state_provider.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.booster_state_provider.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.booster_state_provider.SimpleNotifier — DECLARES_METHOD → gui.goodies.booster_state_provider.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.goodies.booster_state_provider.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.goodies.booster_state_provider._NamedGoodieData — DECLARES_METHOD → gui.goodies.booster_state_provider._NamedGoodieData.getTargetValue (Runtime class dictionary)
- gui.goodies.booster_state_provider._NamedGoodieData — INHERITS → goodies.goodie_helpers.GoodieData (Runtime class __bases__)
- gui.goodies.booster_state_provider — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.goodies.booster_state_provider — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.goodies.booster_state_provider — IMPORTS → logging (Runtime module namespace reference)
- gui.goodies.booster_state_provider — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:31Z | runtime_introspection | Read-only REPL inventory: 138 symbols and 136 relationships.
