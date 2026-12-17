# gui.impl.lobby.personal_reserves.quest_booster_tooltip runtime API

- Module: gui.impl.lobby.personal_reserves.quest_booster_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:46Z
- Symbols: 116
- Resources: 0

## Runtime symbols

### gui.impl.lobby.personal_reserves.quest_booster_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Booster", 
    "BoosterModel", 
    "IGoodiesCache", 
    "ONE_DAY", 
    "QuestBoosterTooltip", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "fillBoosterModelWithData", 
    "getBoostersInGroup", 
    "getFullNameForBoosterIcon"
  ]
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster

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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster._Booster__buildPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster._Booster__getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster._Booster__getActiveBoostersByCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster._Booster__getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster._Booster__readyForEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster._isEnoughMoney

- Kind: method
- Signature: (cls, prices, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getBonusDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getExpiryDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getExpiryDateStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getIsAttainable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getQualityIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getShortLeftTimeStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getTypeAsString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.inCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.isEventBooster

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.isReadyToActivate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.isReadyToUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.isReadyToUse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster", 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.quality

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.sellPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_initialize", 
    "getBoosterID", 
    "getIconId", 
    "getInDepot", 
    "getInDepotExpirableAmount", 
    "getInactivationTime", 
    "getIsExpiringSoon", 
    "getIsNew", 
    "getIsPremium", 
    "getMaxBonus", 
    "getMinBonus", 
    "getNextExpirationAmount", 
    "getNextExpirationTime", 
    "getPriceType", 
    "getReserveKind", 
    "getReserveType", 
    "getState", 
    "getTotalDuration", 
    "getWillExpireAfter", 
    "price", 
    "setBoosterID", 
    "setIconId", 
    "setInDepot", 
    "setInDepotExpirableAmount", 
    "setInactivationTime", 
    "setIsExpiringSoon", 
    "setIsNew", 
    "setIsPremium", 
    "setMaxBonus", 
    "setMinBonus", 
    "setNextExpirationAmount", 
    "setNextExpirationTime", 
    "setReserveKind", 
    "setReserveType", 
    "setState", 
    "setTotalDuration", 
    "setWillExpireAfter"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getBoosterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getIconId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getInDepot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getInDepotExpirableAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getInactivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getIsExpiringSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getMaxBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getMinBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getNextExpirationAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getNextExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getReserveKind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getReserveType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getTotalDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getWillExpireAfter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setBoosterID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setIconId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setInDepot

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setInDepotExpirableAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setInactivationTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setIsExpiringSoon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setIsPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setMaxBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setMinBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setNextExpirationAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setNextExpirationTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setReserveKind

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setReserveType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setTotalDuration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setWillExpireAfter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "demountKitID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache", 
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
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache", 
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
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mentoringLicenseID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache", 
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
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recertificationFormID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache", 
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
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.QuestBoosterTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "boosterID", 
    "goodiesCache", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.QuestBoosterTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.QuestBoosterTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/quest_booster_tooltip.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.QuestBoosterTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.QuestBoosterTooltip"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings"
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.fillBoosterModelWithData

- Kind: function
- Signature: (model, booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "booster"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/personal_reserves/personal_reserves_shared_model_utils.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.getBoostersInGroup

- Kind: function
- Signature: (booster, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "booster", 
      "cache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_utils.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.quest_booster_tooltip.getFullNameForBoosterIcon

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "boosterType", 
      "isPremium", 
      "isExpirable"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 118, 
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

- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getBoosterID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getIconId (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getInDepot (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getInDepotExpirableAmount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getInactivationTime (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getIsExpiringSoon (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getIsNew (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getIsPremium (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getMaxBonus (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getMinBonus (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getNextExpirationAmount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getNextExpirationTime (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getReserveKind (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getReserveType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getState (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getTotalDuration (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.getWillExpireAfter (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setBoosterID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setIconId (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setInDepot (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setInDepotExpirableAmount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setInactivationTime (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setIsExpiringSoon (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setIsNew (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setIsPremium (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setMaxBonus (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setMinBonus (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setNextExpirationAmount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setNextExpirationTime (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setReserveKind (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setReserveType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setState (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setTotalDuration (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.setWillExpireAfter (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel.price (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.BoosterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster._Booster__buildPrice (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster._Booster__getActiveBoosterTypes (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster._Booster__getActiveBoostersByCategory (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster._Booster__getActiveResources (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster._Booster__readyForEvent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster._isEnoughMoney (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getBonusDescription (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getBuyPrice (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getDescription (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getExpiryDate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getExpiryDateStr (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getIsAttainable (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getQualityIcon (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getSellPrice (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getShortLeftTimeStr (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.getTypeAsString (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.buyPrices (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.category (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.inCooldown (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.isAvailable (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.isEventBooster (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.isHidden (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.isReadyToActivate (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.isReadyToUpdate (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.isReadyToUse (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.kpi (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.quality (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.sellPrices (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.Booster — INHERITS → gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.QuestBoosterTooltip — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.QuestBoosterTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.QuestBoosterTooltip — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.QuestBoosterTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.QuestBoosterTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.quest_booster_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:46Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 114 relationships.
