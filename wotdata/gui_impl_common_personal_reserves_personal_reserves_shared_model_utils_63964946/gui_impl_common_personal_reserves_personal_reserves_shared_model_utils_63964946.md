# gui.impl.common.personal_reserves.personal_reserves_shared_model_utils runtime API

- Module: gui.impl.common.personal_reserves.personal_reserves_shared_model_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:11Z
- Symbols: 136
- Resources: 0

## Runtime symbols

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "BOOSTER_STATE_TO_BOOSTER_MODEL_STATE", 
    "BOOST_CATEGORY_TO_RESERVE_TYPE_LOOKUP", 
    "Booster", 
    "BoosterCategory", 
    "BoosterModel", 
    "BoosterModelData", 
    "BoosterUICommon", 
    "BoostersType", 
    "EVENT_BOOSTER_IDS", 
    "GOODIE_RESOURCE_TYPE", 
    "GOODIE_STATE", 
    "GroupCategory", 
    "NO_FUTURE_GIVEN", 
    "ONE_DAY", 
    "ONE_YEAR", 
    "PERSONAL_RESOURCE_ORDER", 
    "PREMIUM_BOOSTER_IDS", 
    "REQ_CRITERIA", 
    "RESERVE_GROUP_CATEGORY_LOOKUP", 
    "ReserveKind", 
    "ReservesGroupModel", 
    "absolute_import", 
    "addBoosterModel", 
    "addEventGroup", 
    "addPersonalBoostersGroup", 
    "addToReserveArrayByCategory", 
    "defaultdict", 
    "fillBoosterModelWithData", 
    "getBoosterGuiType", 
    "getFullNameForBoosterIcon", 
    "getGUIResourceOrder", 
    "getNearestExpirationTimeAndCountForToday", 
    "getNearestExpiryTimeAndAmountByGroup", 
    "getPersonalBoosterModelDataByResourceType", 
    "getReserveKind", 
    "getTotalBoostersByResourceType", 
    "getTotalLimitedBoostersByResourceType", 
    "iteritems", 
    "makeBonuses", 
    "makeLocalServerTime", 
    "namedtuple", 
    "time", 
    "typing"
  ]
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster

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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__buildPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__getActiveBoostersByCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__readyForEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._isEnoughMoney

- Kind: method
- Signature: (cls, prices, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getBonusDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getExpiryDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getExpiryDateStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getIsAttainable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getQualityIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getShortLeftTimeStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getTypeAsString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.inCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isEventBooster

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isReadyToActivate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isReadyToUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isReadyToUse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.quality

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.sellPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterCategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLAN", 
    "EVENT", 
    "PERSONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel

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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getBoosterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIconId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getInDepot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getInDepotExpirableAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getInactivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIsExpiringSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getMaxBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getMinBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getNextExpirationAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getNextExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getReserveKind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getReserveType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getTotalDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getWillExpireAfter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setBoosterID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIconId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setInDepot

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setInDepotExpirableAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setInactivationTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIsExpiringSoon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIsPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setMaxBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setMinBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setNextExpirationAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setNextExpirationTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setReserveKind

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setReserveType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setTotalDuration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setWillExpireAfter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "replace", 
    "validate"
  ], 
  "bases": [
    "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelArgs"
  ]
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData.replace

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/personal_reserves/personal_reserves_shared_model_utils.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData.validate

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/personal_reserves/personal_reserves_shared_model_utils.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "bigIcon", 
    "bigTooltipIcon", 
    "boosterGuiType", 
    "boosterID", 
    "boosterType", 
    "category", 
    "description", 
    "getCooldownAsPercent", 
    "getEffectTimeStr", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getIsAttainable", 
    "getIsPremium", 
    "getUsageLeftTime", 
    "getUsageLeftTimeStr", 
    "icon", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.bigTooltipIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.boosterGuiType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.boosterID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.boosterType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getCooldownAsPercent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getEffectTimeStr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hoursOnly"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getIsAttainable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getUsageLeftTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getUsageLeftTimeStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.GOODIE_RESOURCE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREDITS", 
    "CREW_XP", 
    "FL_XP", 
    "FREE_XP", 
    "FREE_XP_CREW_XP", 
    "FREE_XP_MAIN_XP", 
    "GOLD", 
    "XP"
  ], 
  "bases": []
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.GOODIE_STATE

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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.GroupCategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CLAN", 
    "COMBINED_XP", 
    "CREDITS", 
    "EVENT", 
    "XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.NO_FUTURE_GIVEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ONE_YEAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA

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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA", 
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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReserveKind

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CREDITS", 
    "CREWXP", 
    "FL_XP", 
    "FREEXP", 
    "FREEXPCREWXP", 
    "FREEXPMAINXP", 
    "GOLD", 
    "XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getCategory", 
    "getReserves", 
    "getReservesType", 
    "setCategory", 
    "setReserves"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_group_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.getCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_group_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.getReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_group_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.getReservesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_group_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.setCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_group_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.setReserves

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_group_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.addBoosterModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "boosterArray", 
      "resourceType", 
      "category", 
      "booster", 
      "depotCount", 
      "forcePremium", 
      "showHint"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/personal_reserves/personal_reserves_shared_model_utils.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.addEventGroup

- Kind: function
- Signature: (groupArray, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupArray", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/personal_reserves/personal_reserves_shared_model_utils.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.addPersonalBoostersGroup

- Kind: function
- Signature: (resourceType, boosterModelDataByType, groupArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "resourceType", 
      "boosterModelDataByType", 
      "groupArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/personal_reserves/personal_reserves_shared_model_utils.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.addToReserveArrayByCategory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "reservesArray", 
      "boosters", 
      "category", 
      "cache", 
      "canAddEmpty"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/personal_reserves/personal_reserves_shared_model_utils.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.fillBoosterModelWithData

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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getBoosterGuiType

- Kind: function
- Signature: (boosterType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "boosterType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getFullNameForBoosterIcon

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

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getGUIResourceOrder

- Kind: function
- Signature: (category, boostersByResource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "category", 
      "boostersByResource"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_utils.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getNearestExpirationTimeAndCountForToday

- Kind: function
- Signature: (boosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "boosters"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_utils.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getNearestExpiryTimeAndAmountByGroup

- Kind: function
- Signature: (category, resourceType, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "category", 
      "resourceType", 
      "cache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_utils.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getPersonalBoosterModelDataByResourceType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cache", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/common/personal_reserves/personal_reserves_shared_model_utils.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getReserveKind

- Kind: function
- Signature: (boosterType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "boosterType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/personal_reserves/personal_reserves_shared_model_utils.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getTotalBoostersByResourceType

- Kind: function
- Signature: (category, resourceType, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "category", 
      "resourceType", 
      "cache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_utils.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getTotalLimitedBoostersByResourceType

- Kind: function
- Signature: (category, resourceType, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "category", 
      "resourceType", 
      "cache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_utils.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.makeBonuses

- Kind: function
- Signature: (booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "booster"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/personal_reserves/personal_reserves_shared_model_utils.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.makeLocalServerTime

- Kind: function
- Signature: (serverTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "serverTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.time

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "time() -> floating point number\n\nReturn the current time in seconds since the Epoch.\nFractions of a second may be present if the system clock provides them.", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterCategory — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData.replace (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData.validate (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData — INHERITS → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelArgs (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel._initialize (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getBoosterID (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIconId (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getInDepot (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getInDepotExpirableAmount (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getInactivationTime (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIsExpiringSoon (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIsNew (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIsPremium (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getMaxBonus (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getMinBonus (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getNextExpirationAmount (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getNextExpirationTime (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getPriceType (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getReserveKind (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getReserveType (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getState (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getTotalDuration (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getWillExpireAfter (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setBoosterID (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIconId (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setInDepot (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setInDepotExpirableAmount (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setInactivationTime (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIsExpiringSoon (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIsNew (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIsPremium (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setMaxBonus (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setMinBonus (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setNextExpirationAmount (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setNextExpirationTime (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setReserveKind (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setReserveType (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setState (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setTotalDuration (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setWillExpireAfter (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.price (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getCooldownAsPercent (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getEffectTimeStr (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getFormattedValue (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getFullNameForResource (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getIsAttainable (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getIsPremium (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getUsageLeftTime (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getUsageLeftTimeStr (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.bigIcon (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.bigTooltipIcon (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.boosterGuiType (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.boosterID (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.boosterType (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.category (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.description (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.icon (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.userName (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__buildPrice (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__getActiveBoosterTypes (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__getActiveBoostersByCategory (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__getActiveResources (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__readyForEvent (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._isEnoughMoney (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getBonusDescription (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getBuyPrice (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getDescription (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getExpiryDate (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getExpiryDateStr (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getIsAttainable (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getQualityIcon (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getSellPrice (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getShopIcon (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getShortLeftTimeStr (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getTypeAsString (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.mayPurchase (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.buyPrices (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.category (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.inCooldown (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isAvailable (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isEventBooster (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isHidden (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isReadyToActivate (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isReadyToUpdate (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isReadyToUse (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.kpi (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.quality (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.sellPrices (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — DECLARES_PROPERTY → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster — INHERITS → gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.GroupCategory — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReserveKind — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel._initialize (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.getCategory (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.getReserves (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.getReservesType (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.setCategory (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.setReserves (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:11Z | runtime_introspection | Read-only REPL inventory: 136 symbols and 112 relationships.
