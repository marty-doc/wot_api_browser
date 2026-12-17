# web.web_client_api.shop.stats runtime API

- Module: web.web_client_api.shop.stats
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:40Z
- Symbols: 122
- Resources: 0

## Runtime symbols

### web.web_client_api.shop.stats

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BalanceWebApiMixin", 
    "Currency", 
    "Field", 
    "IEntitlementsController", 
    "IItemsCache", 
    "IStatsRequester", 
    "IWalletController", 
    "PREM_TYPE_TO_ENTITLEMENT", 
    "W2CSchema", 
    "_GetInventoryEntitlementsSchema", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "dependency", 
    "formatBalance", 
    "formatWalletCurrencyStatuses", 
    "hasCollectibleVehicles", 
    "logging", 
    "nations", 
    "time_utils", 
    "viewitems", 
    "w2c", 
    "wg_async", 
    "wg_await"
  ]
}

### web.web_client_api.shop.stats.BalanceWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BalanceWebApiMixin__entitlementsController", 
    "_BalanceWebApiMixin__forceUpdateEntitlementsCache", 
    "_BalanceWebApiMixin__wallet", 
    "getBalance", 
    "getCollectionNations", 
    "getInventoryEntitlements", 
    "getPremiumInfo", 
    "getStats", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.stats.BalanceWebApiMixin._BalanceWebApiMixin__forceUpdateEntitlementsCache

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.BalanceWebApiMixin", 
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

### web.web_client_api.shop.stats.BalanceWebApiMixin.getBalance

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.BalanceWebApiMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.stats.BalanceWebApiMixin.getCollectionNations

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.BalanceWebApiMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.stats.BalanceWebApiMixin.getInventoryEntitlements

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.BalanceWebApiMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.stats.BalanceWebApiMixin.getPremiumInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.BalanceWebApiMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.stats.BalanceWebApiMixin.getStats

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.BalanceWebApiMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.stats.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.shop.stats.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### web.web_client_api.shop.stats.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.stats.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IEntitlementsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "forceUpdateCache", 
    "getBalanceEntitlementFromCache", 
    "getConsumedEntitlementFromCache", 
    "getGrantedEntitlementFromCache", 
    "isCacheInited", 
    "isCodesWasFailedInLastRequest", 
    "onCacheUpdated", 
    "updateCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### web.web_client_api.shop.stats.IEntitlementsController.forceUpdateCache

- Kind: method
- Signature: (self, codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IEntitlementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "codes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IEntitlementsController.getBalanceEntitlementFromCache

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IEntitlementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IEntitlementsController.getConsumedEntitlementFromCache

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IEntitlementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IEntitlementsController.getGrantedEntitlementFromCache

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IEntitlementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IEntitlementsController.isCacheInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IEntitlementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IEntitlementsController.isCodesWasFailedInLastRequest

- Kind: method
- Signature: (self, codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IEntitlementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "codes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IEntitlementsController.updateCache

- Kind: method
- Signature: (self, codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IEntitlementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "codes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### web.web_client_api.shop.stats.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IItemsCache"
}

### web.web_client_api.shop.stats.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IItemsCache"
}

### web.web_client_api.shop.stats.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IItemsCache"
}

### web.web_client_api.shop.stats.IStatsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "SPA", 
    "accountDossier", 
    "activePremiumExpiryTime", 
    "activePremiumType", 
    "actualBpcoin", 
    "actualCredits", 
    "actualCrystal", 
    "actualEquipCoin", 
    "actualEventCoin", 
    "actualFreeXP", 
    "actualGold", 
    "actualMoney", 
    "additionalXPCache", 
    "applyAdditionalWoTPlusXPCount", 
    "applyAdditionalXPCount", 
    "attributes", 
    "bpcoin", 
    "clanDBID", 
    "clanInfo", 
    "credits", 
    "crystal", 
    "dailyAppliedAdditionalXP", 
    "dailyPlayHours", 
    "denunciationsLeft", 
    "dummySessionStats", 
    "dynamicCurrencies", 
    "eliteVehicles", 
    "entitlements", 
    "equipCoin", 
    "eventCoin", 
    "freeTankmenLeft", 
    "freeVehiclesLeft", 
    "freeXP", 
    "getABGroup", 
    "getCacheValue", 
    "getDailyTimeLimits", 
    "getDynamicMoney", 
    "getMapsBlackList", 
    "getMaxResearchedLevel", 
    "getMaxResearchedLevelByNations", 
    "getMoneyExt", 
    "getPlayTimeLimits", 
    "getWeeklyTimeLimits", 
    "getWeeklyVehicleCrystals", 
    "globalRating", 
    "globalVehicleLocks", 
    "gold", 
    "initialUnlocks", 
    "isActivePremium", 
    "isAnonymousRestricted", 
    "isEmergencyModeEnabled", 
    "isPremium", 
    "isResourcesConsumptionAllowed", 
    "isSsrPlayEnabled", 
    "isTeamKiller", 
    "luiVersion", 
    "money", 
    "multipliedRankedVehicles", 
    "multipliedVehicles", 
    "oldVehInvIDs", 
    "piggyBank", 
    "playLimits", 
    "postProgressionXP", 
    "premiumInfo", 
    "prestigeMilestonesAchieved", 
    "restrictions", 
    "tankmenBerthsCount", 
    "todayPlayHours", 
    "totalPremiumExpiryTime", 
    "unlocks", 
    "vehicleSellsLeft", 
    "vehicleSlots", 
    "vehicleTypeLocks", 
    "vehiclesXPs"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### web.web_client_api.shop.stats.IStatsRequester.SPA

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.accountDossier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.activePremiumExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.activePremiumType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.actualBpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.actualCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.actualCrystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.actualEquipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.actualEventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.actualFreeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.actualGold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.actualMoney

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.additionalXPCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.applyAdditionalWoTPlusXPCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.applyAdditionalXPCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.attributes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.clanDBID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.clanInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.dailyAppliedAdditionalXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.dailyPlayHours

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.denunciationsLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.dummySessionStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.dynamicCurrencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.eliteVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.entitlements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.freeTankmenLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.freeVehiclesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.getABGroup

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IStatsRequester.getCacheValue

- Kind: method
- Signature: (self, key, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IStatsRequester.getDailyTimeLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IStatsRequester.getDynamicMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IStatsRequester.getMapsBlackList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IStatsRequester.getMaxResearchedLevel

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IStatsRequester.getMaxResearchedLevelByNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IStatsRequester.getMoneyExt

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IStatsRequester.getPlayTimeLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IStatsRequester.getWeeklyTimeLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IStatsRequester.getWeeklyVehicleCrystals

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IStatsRequester.globalRating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.globalVehicleLocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.initialUnlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.isActivePremium

- Kind: method
- Signature: (self, checkPremiumType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkPremiumType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.IStatsRequester.isAnonymousRestricted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.isEmergencyModeEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.isResourcesConsumptionAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.isSsrPlayEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.luiVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.money

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.multipliedRankedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.multipliedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.oldVehInvIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.piggyBank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.playLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.postProgressionXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.premiumInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.prestigeMilestonesAchieved

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.restrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.tankmenBerthsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.todayPlayHours

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.totalPremiumExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.unlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.vehicleSellsLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.vehicleSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.vehicleTypeLocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IStatsRequester.vehiclesXPs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

### web.web_client_api.shop.stats.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### web.web_client_api.shop.stats.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IWalletController"
}

### web.web_client_api.shop.stats.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IWalletController"
}

### web.web_client_api.shop.stats.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IWalletController"
}

### web.web_client_api.shop.stats.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IWalletController"
}

### web.web_client_api.shop.stats.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IWalletController"
}

### web.web_client_api.shop.stats.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.shop.stats._GetInventoryEntitlementsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "codes", 
    "force"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.shop.stats._logger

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

### web.web_client_api.shop.stats.formatBalance

- Kind: function
- Signature: (stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "stats"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/web/common.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.formatWalletCurrencyStatuses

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.stats.hasCollectibleVehicles

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.stats.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### web.web_client_api.shop.stats.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stats.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- web.web_client_api.shop.stats.BalanceWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stats.BalanceWebApiMixin._BalanceWebApiMixin__forceUpdateEntitlementsCache (Runtime class dictionary)
- web.web_client_api.shop.stats.BalanceWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stats.BalanceWebApiMixin.getBalance (Runtime class dictionary)
- web.web_client_api.shop.stats.BalanceWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stats.BalanceWebApiMixin.getCollectionNations (Runtime class dictionary)
- web.web_client_api.shop.stats.BalanceWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stats.BalanceWebApiMixin.getInventoryEntitlements (Runtime class dictionary)
- web.web_client_api.shop.stats.BalanceWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stats.BalanceWebApiMixin.getPremiumInfo (Runtime class dictionary)
- web.web_client_api.shop.stats.BalanceWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stats.BalanceWebApiMixin.getStats (Runtime class dictionary)
- web.web_client_api.shop.stats.BalanceWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stats.Currency — DECLARES_METHOD → web.web_client_api.shop.stats.Currency.convertExternal (Runtime class dictionary)
- web.web_client_api.shop.stats.Currency — DECLARES_METHOD → web.web_client_api.shop.stats.Currency.currencyExternalName (Runtime class dictionary)
- web.web_client_api.shop.stats.Currency — DECLARES_METHOD → web.web_client_api.shop.stats.Currency.currencyInternalName (Runtime class dictionary)
- web.web_client_api.shop.stats.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.shop.stats.Field — DECLARES_METHOD → web.web_client_api.shop.stats.Field.hasType (Runtime class dictionary)
- web.web_client_api.shop.stats.Field — DECLARES_METHOD → web.web_client_api.shop.stats.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.shop.stats.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stats.IEntitlementsController — DECLARES_METHOD → web.web_client_api.shop.stats.IEntitlementsController.forceUpdateCache (Runtime class dictionary)
- web.web_client_api.shop.stats.IEntitlementsController — DECLARES_METHOD → web.web_client_api.shop.stats.IEntitlementsController.getBalanceEntitlementFromCache (Runtime class dictionary)
- web.web_client_api.shop.stats.IEntitlementsController — DECLARES_METHOD → web.web_client_api.shop.stats.IEntitlementsController.getConsumedEntitlementFromCache (Runtime class dictionary)
- web.web_client_api.shop.stats.IEntitlementsController — DECLARES_METHOD → web.web_client_api.shop.stats.IEntitlementsController.getGrantedEntitlementFromCache (Runtime class dictionary)
- web.web_client_api.shop.stats.IEntitlementsController — DECLARES_METHOD → web.web_client_api.shop.stats.IEntitlementsController.isCacheInited (Runtime class dictionary)
- web.web_client_api.shop.stats.IEntitlementsController — DECLARES_METHOD → web.web_client_api.shop.stats.IEntitlementsController.isCodesWasFailedInLastRequest (Runtime class dictionary)
- web.web_client_api.shop.stats.IEntitlementsController — DECLARES_METHOD → web.web_client_api.shop.stats.IEntitlementsController.updateCache (Runtime class dictionary)
- web.web_client_api.shop.stats.IEntitlementsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.shop.stats.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.stats.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.shop.stats.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.stats.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.shop.stats.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.stats.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.shop.stats.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.stats.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.shop.stats.IItemsCache — DECLARES_PROPERTY → web.web_client_api.shop.stats.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.shop.stats.IItemsCache — DECLARES_PROPERTY → web.web_client_api.shop.stats.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.shop.stats.IItemsCache — DECLARES_PROPERTY → web.web_client_api.shop.stats.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.shop.stats.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_METHOD → web.web_client_api.shop.stats.IStatsRequester.getABGroup (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_METHOD → web.web_client_api.shop.stats.IStatsRequester.getCacheValue (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_METHOD → web.web_client_api.shop.stats.IStatsRequester.getDailyTimeLimits (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_METHOD → web.web_client_api.shop.stats.IStatsRequester.getDynamicMoney (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_METHOD → web.web_client_api.shop.stats.IStatsRequester.getMapsBlackList (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_METHOD → web.web_client_api.shop.stats.IStatsRequester.getMaxResearchedLevel (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_METHOD → web.web_client_api.shop.stats.IStatsRequester.getMaxResearchedLevelByNations (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_METHOD → web.web_client_api.shop.stats.IStatsRequester.getMoneyExt (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_METHOD → web.web_client_api.shop.stats.IStatsRequester.getPlayTimeLimits (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_METHOD → web.web_client_api.shop.stats.IStatsRequester.getWeeklyTimeLimits (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_METHOD → web.web_client_api.shop.stats.IStatsRequester.getWeeklyVehicleCrystals (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_METHOD → web.web_client_api.shop.stats.IStatsRequester.isActivePremium (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.SPA (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.accountDossier (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.activePremiumExpiryTime (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.activePremiumType (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.actualBpcoin (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.actualCredits (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.actualCrystal (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.actualEquipCoin (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.actualEventCoin (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.actualFreeXP (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.actualGold (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.actualMoney (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.additionalXPCache (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.applyAdditionalWoTPlusXPCount (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.applyAdditionalXPCount (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.attributes (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.bpcoin (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.clanDBID (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.clanInfo (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.credits (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.crystal (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.dailyAppliedAdditionalXP (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.dailyPlayHours (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.denunciationsLeft (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.dummySessionStats (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.dynamicCurrencies (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.eliteVehicles (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.entitlements (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.equipCoin (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.eventCoin (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.freeTankmenLeft (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.freeVehiclesLeft (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.freeXP (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.globalRating (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.globalVehicleLocks (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.gold (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.initialUnlocks (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.isAnonymousRestricted (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.isEmergencyModeEnabled (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.isPremium (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.isResourcesConsumptionAllowed (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.isSsrPlayEnabled (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.isTeamKiller (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.luiVersion (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.money (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.multipliedRankedVehicles (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.multipliedVehicles (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.oldVehInvIDs (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.piggyBank (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.playLimits (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.postProgressionXP (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.premiumInfo (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.prestigeMilestonesAchieved (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.restrictions (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.tankmenBerthsCount (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.todayPlayHours (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.totalPremiumExpiryTime (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.unlocks (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.vehicleSellsLeft (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.vehicleSlots (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.vehicleTypeLocks (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — DECLARES_PROPERTY → web.web_client_api.shop.stats.IStatsRequester.vehiclesXPs (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.shop.stats.IWalletController — DECLARES_PROPERTY → web.web_client_api.shop.stats.IWalletController.componentsStatuses (Runtime property descriptor)
- web.web_client_api.shop.stats.IWalletController — DECLARES_PROPERTY → web.web_client_api.shop.stats.IWalletController.isAvailable (Runtime property descriptor)
- web.web_client_api.shop.stats.IWalletController — DECLARES_PROPERTY → web.web_client_api.shop.stats.IWalletController.isNotAvailable (Runtime property descriptor)
- web.web_client_api.shop.stats.IWalletController — DECLARES_PROPERTY → web.web_client_api.shop.stats.IWalletController.isSyncing (Runtime property descriptor)
- web.web_client_api.shop.stats.IWalletController — DECLARES_PROPERTY → web.web_client_api.shop.stats.IWalletController.status (Runtime property descriptor)
- web.web_client_api.shop.stats.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.shop.stats.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.shop.stats._GetInventoryEntitlementsSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.stats — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- web.web_client_api.shop.stats — IMPORTS → adisp (Runtime module namespace reference)
- web.web_client_api.shop.stats — IMPORTS → helpers.dependency (Runtime module namespace reference)
- web.web_client_api.shop.stats — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- web.web_client_api.shop.stats — IMPORTS → logging (Runtime module namespace reference)
- web.web_client_api.shop.stats — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:40Z | runtime_introspection | Read-only REPL inventory: 122 symbols and 119 relationships.
