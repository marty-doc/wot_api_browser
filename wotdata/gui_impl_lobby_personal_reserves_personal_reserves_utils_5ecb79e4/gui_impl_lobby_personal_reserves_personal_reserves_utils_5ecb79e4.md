# gui.impl.lobby.personal_reserves.personal_reserves_utils runtime API

- Module: gui.impl.lobby.personal_reserves.personal_reserves_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:01:00Z
- Symbols: 121
- Resources: 0

## Runtime symbols

### gui.impl.lobby.personal_reserves.personal_reserves_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "Array", 
    "BoosterCategory", 
    "CLAN_RESOURCE_ORDER_BY_GROUP", 
    "CategoryType", 
    "DisabledCategory", 
    "EVENT_RESOURCE_ORDER", 
    "GOODIE_RESOURCE_TYPE", 
    "GOODIE_STATE", 
    "IBoostersStateProvider", 
    "IGoodiesCache", 
    "IWebController", 
    "ONE_DAY", 
    "PERSONAL_RESOURCE_ORDER", 
    "PREMIUM_BOOSTER_IDS", 
    "REQ_CRITERIA", 
    "RequestCriteria", 
    "_BOOSTER_CATEGORY_TO_MODEL_ENUM", 
    "addDisabledCategories", 
    "canBuyBooster", 
    "findNearestExpiryTimeInBoostersList", 
    "generatePersonalReserveTick", 
    "getActiveBoosters", 
    "getActiveClanBoosters", 
    "getBoostersInGroup", 
    "getGUIResourceOrder", 
    "getNearestExpirationTimeAndCountForToday", 
    "getNearestExpiryTimeAndAmountByGroup", 
    "getNearestExpiryTimeForToday", 
    "getSummedBoosterCount", 
    "getTotalBoostersByResourceAndPremium", 
    "getTotalBoostersByResourceType", 
    "getTotalLimitedBoostersByResourceType", 
    "getTotalLimitedReserves", 
    "getTotalReadyReserves", 
    "isCategoryActive", 
    "replace_none_kwargs", 
    "typing"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.BoosterCategory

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

### gui.impl.lobby.personal_reserves.personal_reserves_utils.CategoryType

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

### gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getCategoryType", 
    "getIsDisabled", 
    "setCategoryType", 
    "setIsDisabled"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory.getCategoryType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory.setCategoryType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.GOODIE_RESOURCE_TYPE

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

### gui.impl.lobby.personal_reserves.personal_reserves_utils.GOODIE_STATE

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

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getBoosterPriceData

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.haveBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.isBoosterHiddenInShop

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.personalGoodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA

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

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria"
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.addDisabledCategories

- Kind: function
- Signature: (modelArray, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.canBuyBooster

- Kind: function
- Signature: (booster, itemsCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.findNearestExpiryTimeInBoostersList

- Kind: function
- Signature: (goodies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.generatePersonalReserveTick

- Kind: function
- Signature: (boosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getActiveBoosters

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getActiveClanBoosters

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getBoostersInGroup

- Kind: function
- Signature: (booster, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getGUIResourceOrder

- Kind: function
- Signature: (category, boostersByResource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getNearestExpirationTimeAndCountForToday

- Kind: function
- Signature: (boosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getNearestExpiryTimeAndAmountByGroup

- Kind: function
- Signature: (category, resourceType, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getNearestExpiryTimeForToday

- Kind: function
- Signature: (cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getSummedBoosterCount

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getTotalBoostersByResourceAndPremium

- Kind: function
- Signature: (booster, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getTotalBoostersByResourceType

- Kind: function
- Signature: (category, resourceType, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getTotalLimitedBoostersByResourceType

- Kind: function
- Signature: (category, resourceType, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getTotalLimitedReserves

- Kind: function
- Signature: (cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getTotalReadyReserves

- Kind: function
- Signature: (cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.isCategoryActive

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.personal_reserves_utils.replace_none_kwargs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addArray (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addBool (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addMap (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addNumber (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addReal (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addResource (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addString (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addViewModel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.clear (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.getValue (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.invalidate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.remove (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.removeValues (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.reserve (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setArray (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setBool (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setMap (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setNumber (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setReal (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setResource (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setString (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setViewModel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.transaction (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.BoosterCategory — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.CategoryType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory.getCategoryType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory.setCategoryType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getActiveBoosterTypes (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getActiveResources (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getBooster (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getBoosterPriceData (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getBoosters (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getClanReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.haveBooster (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.isBoosterHiddenInShop (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.personalGoodies (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.addListener (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.changeState (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.fini (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getAccountProfile (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getClanCommonData (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getClanDbID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getClanDossier (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getLimits (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getStateID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getWebRequester (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.init (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.invalidate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.isLoggedOn (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.login (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.onStateUpdated (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.removeListener (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.requestUsers (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.resyncLogin (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.sendRequest (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.start (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.stop (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.isStarted (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria.getConditions (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria.conditions (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.replace_none_kwargs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:01:00Z | runtime_introspection | Read-only REPL inventory: 121 symbols and 100 relationships.
