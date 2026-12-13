# gui.impl.common.personal_reserves.personal_reserves_shared_model_utils runtime API

- Module: gui.impl.common.personal_reserves.personal_reserves_shared_model_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:35Z
- Symbols: 136
- Resources: 0

## Runtime symbols

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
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
  "attribute_count": 37, 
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
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__getActiveBoostersByCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__readyForEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._isEnoughMoney

- Kind: method
- Signature: (cls, prices, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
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
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getExpiryDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getExpiryDateStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getIsAttainable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getQualityIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getShortLeftTimeStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getTypeAsString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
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
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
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
  "attribute_count": 14, 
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
  "attribute_count": 41, 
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
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getBoosterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIconId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getInDepot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getInDepotExpirableAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getInactivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIsExpiringSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getMaxBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getMinBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getNextExpirationAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getNextExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getReserveKind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getReserveType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getTotalDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getWillExpireAfter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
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
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIconId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setInDepot

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setInDepotExpirableAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setInactivationTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIsExpiringSoon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIsPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setMaxBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setMinBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setNextExpirationAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setNextExpirationTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setReserveKind

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setReserveType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setTotalDuration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setWillExpireAfter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData.validate

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getEffectTimeStr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getIsAttainable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getUsageLeftTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getUsageLeftTimeStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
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
  "attribute_count": 10, 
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
  "attribute_count": 5, 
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
  "attribute_count": 16, 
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
  "attribute_count": 41, 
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
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReserveKind

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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
  "attribute_count": 10, 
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
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.getCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.getReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.getReservesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.setCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.setReserves

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.addBoosterModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.addEventGroup

- Kind: function
- Signature: (groupArray, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.addPersonalBoostersGroup

- Kind: function
- Signature: (resourceType, boosterModelDataByType, groupArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.addToReserveArrayByCategory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "attribute_count": 9, 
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
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getBoosterGuiType

- Kind: function
- Signature: (boosterType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getFullNameForBoosterIcon

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getGUIResourceOrder

- Kind: function
- Signature: (category, boostersByResource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getNearestExpirationTimeAndCountForToday

- Kind: function
- Signature: (boosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getNearestExpiryTimeAndAmountByGroup

- Kind: function
- Signature: (category, resourceType, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getPersonalBoosterModelDataByResourceType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getReserveKind

- Kind: function
- Signature: (boosterType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getTotalBoostersByResourceType

- Kind: function
- Signature: (category, resourceType, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getTotalLimitedBoostersByResourceType

- Kind: function
- Signature: (category, resourceType, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.makeBonuses

- Kind: function
- Signature: (booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.makeLocalServerTime

- Kind: function
- Signature: (serverTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.time

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T22:47:37Z | runtime_introspection | Read-only REPL inventory: 136 symbols and 112 relationships.
- 2026-12-13T12:20:35Z | runtime_introspection | Read-only REPL inventory: 136 symbols and 112 relationships.
