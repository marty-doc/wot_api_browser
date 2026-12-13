# comp7.gui.game_control.comp7_shop_controller runtime API

- Module: comp7.gui.game_control.comp7_shop_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:31Z
- Symbols: 136
- Resources: 0

## Runtime symbols

### comp7.gui.game_control.comp7_shop_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "AsyncReturn", 
    "Comp7ShopController", 
    "Enum", 
    "Event", 
    "IComp7Controller", 
    "IComp7ShopController", 
    "IWotShopController", 
    "R", 
    "Rank", 
    "ResponseData", 
    "ResponseStatus", 
    "SM_TYPE", 
    "ShopControllerStatus", 
    "ShopPageProductInfo", 
    "WotShopPrice", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "comp7_shared", 
    "dependency", 
    "findFirst", 
    "logging", 
    "namedtuple", 
    "pushMessage", 
    "typing", 
    "viewitems", 
    "wg_async", 
    "wg_await"
  ]
}

### comp7.gui.game_control.comp7_shop_controller.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_Comp7ShopController__PRODUCTS_STOREFRONT", 
    "_Comp7ShopController__comp7Controller", 
    "_Comp7ShopController__convertCategoriesToRanks", 
    "_Comp7ShopController__convertProducts", 
    "_Comp7ShopController__isResponseReadyToProcess", 
    "_Comp7ShopController__onConfigChanged", 
    "_Comp7ShopController__onNewMaxRank", 
    "_Comp7ShopController__processDiscounts", 
    "_Comp7ShopController__processShopResponse", 
    "_Comp7ShopController__requestProducts", 
    "_Comp7ShopController__resetCache", 
    "_Comp7ShopController__sendNewDiscountsForRankMessage", 
    "_Comp7ShopController__sendNewProductsForRankMessage", 
    "_Comp7ShopController__sendPurchaseErrorSystemMessage", 
    "_Comp7ShopController__setStatus", 
    "_Comp7ShopController__shopController", 
    "buyProduct", 
    "fini", 
    "getProducts", 
    "hasNewDiscounts", 
    "hasNewProducts", 
    "init", 
    "isShopEnabled", 
    "onConnected", 
    "onDisconnected", 
    "validateCachedProducts"
  ], 
  "bases": [
    "comp7.skeletons.gui.game_control.IComp7ShopController"
  ]
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__convertCategoriesToRanks

- Kind: method
- Signature: (self, categories)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__convertProducts

- Kind: method
- Signature: (self, products, accountLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__isResponseReadyToProcess

- Kind: method
- Signature: (self, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__onConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__onNewMaxRank

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__processDiscounts

- Kind: method
- Signature: (self, categories)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__processShopResponse

- Kind: method
- Signature: (self, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__requestProducts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__resetCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__sendNewDiscountsForRankMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__sendNewProductsForRankMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__sendPurchaseErrorSystemMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__setStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.buyProduct

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.getProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.hasNewDiscounts

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.hasNewProducts

- Kind: method
- Signature: (self, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.isShopEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.validateCachedProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.game_control.comp7_shop_controller.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Enum"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7ShopController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "buyProduct", 
    "getProducts", 
    "hasNewDiscounts", 
    "hasNewProducts", 
    "isShopEnabled", 
    "onDataUpdated", 
    "onShopStateChanged", 
    "validateCachedProducts"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.buyProduct

- Kind: method
- Signature: (self, productCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.getProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.hasNewDiscounts

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.hasNewProducts

- Kind: method
- Signature: (self, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.isShopEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.validateCachedProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7ShopController"
}

### comp7.gui.game_control.comp7_shop_controller.IWotShopController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.wgcg.wot_shop.controller.IShopController"
  ]
}

### comp7.gui.game_control.comp7_shop_controller.Rank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "FIFTH", 
    "FIRST", 
    "FOURTH", 
    "SECOND", 
    "SIXTH", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.game_control.comp7_shop_controller.ResponseData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ResponseData(status, products, accountLimits, categories)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "accountLimits", 
    "categories", 
    "products", 
    "status"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.gui.game_control.comp7_shop_controller.ResponseData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ResponseData"
}

### comp7.gui.game_control.comp7_shop_controller.ResponseData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ResponseData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ResponseData"
}

### comp7.gui.game_control.comp7_shop_controller.ResponseData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ResponseData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ResponseData"
}

### comp7.gui.game_control.comp7_shop_controller.ResponseData.accountLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ResponseData"
}

### comp7.gui.game_control.comp7_shop_controller.ResponseData.categories

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ResponseData"
}

### comp7.gui.game_control.comp7_shop_controller.ResponseData.products

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ResponseData"
}

### comp7.gui.game_control.comp7_shop_controller.ResponseData.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ResponseData"
}

### comp7.gui.game_control.comp7_shop_controller.ResponseStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "FAILED", 
    "FAILED_BY_TIMEOUT", 
    "PROCESSED", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.game_control.comp7_shop_controller.ShopControllerStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DATA_READY", 
    "ERROR", 
    "IDLE", 
    "PENDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ShopPageProductInfo(code, description, rank, category, purchasable, entitlements, currencyName, originalPrice, discountPrice, limitedQuantity, limitsPurchaseAllowed, discounts)

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "category", 
    "code", 
    "currencyName", 
    "description", 
    "discountPrice", 
    "discounts", 
    "entitlements", 
    "limitedQuantity", 
    "limitsPurchaseAllowed", 
    "originalPrice", 
    "purchasable", 
    "rank"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ShopPageProductInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ShopPageProductInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.code

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.currencyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.discountPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.discounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.entitlements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.limitedQuantity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.limitsPurchaseAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.originalPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.purchasable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

### comp7.gui.game_control.comp7_shop_controller.WotShopPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

WotShopPrice(currency, value)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currency", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.gui.game_control.comp7_shop_controller.WotShopPrice._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.WotShopPrice"
}

### comp7.gui.game_control.comp7_shop_controller.WotShopPrice._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new WotShopPrice object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.WotShopPrice"
}

### comp7.gui.game_control.comp7_shop_controller.WotShopPrice._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new WotShopPrice object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.WotShopPrice"
}

### comp7.gui.game_control.comp7_shop_controller.WotShopPrice.currency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.WotShopPrice"
}

### comp7.gui.game_control.comp7_shop_controller.WotShopPrice.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.WotShopPrice"
}

### comp7.gui.game_control.comp7_shop_controller._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### comp7.gui.game_control.comp7_shop_controller.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_shop_controller.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_shop_controller.pushMessage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_shop_controller.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_shop_controller.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_shop_controller.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.game_control.comp7_shop_controller.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__convertCategoriesToRanks (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__convertProducts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__isResponseReadyToProcess (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__onConfigChanged (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__onNewMaxRank (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__processDiscounts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__processShopResponse (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__requestProducts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__resetCache (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__sendNewDiscountsForRankMessage (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__sendNewProductsForRankMessage (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__sendPurchaseErrorSystemMessage (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__setStatus (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.buyProduct (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.fini (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.getProducts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.hasNewDiscounts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.hasNewProducts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.init (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.onConnected (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.onDisconnected (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.validateCachedProducts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.isShopEnabled (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController — INHERITS → comp7.skeletons.gui.game_control.IComp7ShopController (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.Enum — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.Enum._convert (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.IComp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.buyProduct (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.getProducts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.hasNewDiscounts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.hasNewProducts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7ShopController — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.validateCachedProducts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7ShopController — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.isShopEnabled (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7ShopController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.IWotShopController — INHERITS → gui.wgcg.wot_shop.controller.IShopController (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.Rank — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.ResponseData — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.ResponseData._asdict (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.ResponseData — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.ResponseData._make (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.ResponseData — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.ResponseData._replace (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.ResponseData — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.ResponseData.accountLimits (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ResponseData — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.ResponseData.categories (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ResponseData — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.ResponseData.products (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ResponseData — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.ResponseData.status (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ResponseData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.ResponseStatus — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.ShopControllerStatus — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo._asdict (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo._make (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo._replace (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.category (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.code (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.currencyName (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.description (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.discountPrice (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.discounts (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.entitlements (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.limitedQuantity (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.limitsPurchaseAllowed (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.originalPrice (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.purchasable (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.rank (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.WotShopPrice — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.WotShopPrice._asdict (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.WotShopPrice — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.WotShopPrice._make (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.WotShopPrice — DECLARES_METHOD → comp7.gui.game_control.comp7_shop_controller.WotShopPrice._replace (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.WotShopPrice — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.WotShopPrice.currency (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.WotShopPrice — DECLARES_PROPERTY → comp7.gui.game_control.comp7_shop_controller.WotShopPrice.value (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.WotShopPrice — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.game_control.comp7_shop_controller — IMPORTS → Event (Runtime module namespace reference)
- comp7.gui.game_control.comp7_shop_controller — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.game_control.comp7_shop_controller — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.gui.game_control.comp7_shop_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.game_control.comp7_shop_controller — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.game_control.comp7_shop_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:40Z | runtime_introspection | Read-only REPL inventory: 136 symbols and 136 relationships.
