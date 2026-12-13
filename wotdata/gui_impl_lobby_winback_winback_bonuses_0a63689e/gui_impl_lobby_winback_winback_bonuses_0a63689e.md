# gui.impl.lobby.winback.winback_bonuses runtime API

- Module: gui.impl.lobby.winback.winback_bonuses
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:12Z
- Symbols: 463
- Resources: 0

## Runtime symbols

### gui.impl.lobby.winback.winback_bonuses

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BlueprintBonusTypes", 
    "GoodiesBonus", 
    "IGoodiesCache", 
    "IWinbackController", 
    "Money", 
    "ONE_DAY", 
    "OrderedDict", 
    "RentType", 
    "RewardName", 
    "SimpleBonus", 
    "TOOLTIPS_CONSTANTS", 
    "Vehicle", 
    "WinbackSelectableBonus", 
    "WinbackSelectableRewardManager", 
    "WinbackVehicleBonus", 
    "WinbackVehicleDiscountBonus", 
    "backport", 
    "dependency", 
    "first", 
    "getDiscountFromBlueprint", 
    "getDiscountFromGoody", 
    "getNonCompensationToken", 
    "getPriceWithDiscount", 
    "getServerUTCTime", 
    "getUnlockPrice", 
    "getWinbackRewardsTimeLeft"
  ]
}

### gui.impl.lobby.winback.winback_bonuses.BlueprintBonusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BLUEPRINTS", 
    "BLUEPRINTS_ANY", 
    "FINAL_BLUEPRINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "GOODIES", 
    "_GoodiesBonus__getCommonAwardsVOs", 
    "_GoodiesBonus__itemTooltip", 
    "_GoodiesBonus__makeBoosterVO", 
    "_getGoodies", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getBoosters", 
    "getDemountKits", 
    "getDiscounts", 
    "getList", 
    "getMentoringLicenses", 
    "getRecertificationForms", 
    "getWrappedLootBoxesBonusList", 
    "goodiesCache", 
    "hasIconFormat", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._GoodiesBonus__itemTooltip

- Kind: method
- Signature: (booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._GoodiesBonus__makeBoosterVO

- Kind: method
- Signature: (booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._getGoodies

- Kind: method
- Signature: (self, goodieGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getDemountKits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getDiscounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getMentoringLicenses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getRecertificationForms

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

### gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.GoodiesBonus"
}

### gui.impl.lobby.winback.winback_bonuses.IGoodiesCache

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

### gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_bonuses.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.winback.winback_bonuses.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonuses.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonuses.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonuses.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonuses.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonuses.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonuses.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonuses.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonuses.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonuses.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonuses.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonuses.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonuses.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonuses.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonuses.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonuses.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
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

### gui.impl.lobby.winback.winback_bonuses.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Money"
}

### gui.impl.lobby.winback.winback_bonuses.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.winback.winback_bonuses.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

### gui.impl.lobby.winback.winback_bonuses.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.OrderedDict"
}

### gui.impl.lobby.winback.winback_bonuses.RentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLES", 
    "TIME", 
    "WINS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.winback.winback_bonuses.RewardName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "SELECTABLE_VEHICLE_DISCOUNT", 
    "SELECTABLE_VEHICLE_FOR_GIFT", 
    "VEHICLE_DISCOUNT", 
    "VEHICLE_FOR_GIFT", 
    "VEHICLE_FOR_RENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_SimpleBonus__getCommonAwardsVOs", 
    "_format", 
    "_getWrappedBonusList", 
    "carouselFormat", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getCompensationReason", 
    "getContext", 
    "getDescription", 
    "getIcon", 
    "getIconBySize", 
    "getIconLabel", 
    "getIconResource", 
    "getLightViewModelData", 
    "getList", 
    "getName", 
    "getTooltip", 
    "getTooltipData", 
    "getTooltipIcon", 
    "getValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "hasIconFormat", 
    "isCompensation", 
    "isEqual", 
    "isShowInGUI", 
    "itemsCache", 
    "setValue", 
    "updateContext", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus._SimpleBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus._format

- Kind: method
- Signature: (self, styleSubset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.carouselFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getCompensationReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getIconResource

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getTooltipData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getWrappedEpicBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.isCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.isEqual

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.updateContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.SimpleBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.SimpleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.winback.winback_bonuses.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 350, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.Vehicle"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getFirstGift", 
    "getLevel", 
    "getPurchaseDiscount", 
    "getResearchDiscount", 
    "getToken", 
    "getTooltip"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getFirstGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getPurchaseDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getResearchDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_MULTIPLE_GIFT_PROCESSOR", 
    "_winbackController", 
    "getBonusOffer", 
    "getFirstOfferGift", 
    "getRawBonusOptions", 
    "isFeatureReward"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager.getBonusOffer

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager.getFirstOfferGift

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager.getRawBonusOptions

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager.isFeatureReward

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_createVehicleTooltip", 
    "_getRentTooltip", 
    "_getVehData", 
    "getCrewLevel", 
    "getRentData", 
    "getRentName", 
    "getRentType", 
    "getRentValue", 
    "getTooltip", 
    "getUnlockModules", 
    "getVehicle", 
    "getVehicleCDs", 
    "isRent"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus._createVehicleTooltip

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus._getRentTooltip

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus._getVehData

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getCrewLevel

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getRentData

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getRentName

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getRentType

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getRentValue

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getUnlockModules

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getVehicle

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getVehicleCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.isRent

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_createVehicleTooltip", 
    "_getBlueprintCount", 
    "_getPrices", 
    "currencyDiscount", 
    "getPrices", 
    "getResources", 
    "getXPs", 
    "goodiesCache", 
    "xpDiscount"
  ], 
  "bases": [
    "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus"
  ]
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus._createVehicleTooltip

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus._getBlueprintCount

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus._getPrices

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus.getPrices

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus.getResources

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus"
}

### gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus.getXPs

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus"
}

### gui.impl.lobby.winback.winback_bonuses.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_bonuses.getDiscountFromBlueprint

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_bonuses.getDiscountFromGoody

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_bonuses.getNonCompensationToken

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_bonuses.getPriceWithDiscount

- Kind: function
- Signature: (price, resourceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_bonuses.getServerUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_bonuses.getUnlockPrice

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_bonuses.getWinbackRewardsTimeLeft

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.impl.lobby.winback.winback_bonuses.BlueprintBonusTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._GoodiesBonus__itemTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._GoodiesBonus__makeBoosterVO (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._getGoodies (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.GoodiesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.format (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getBoosters (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.hasIconFormat (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.GoodiesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.GoodiesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IWinbackController.getQuestType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IWinbackController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IWinbackController.isFinished (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money._Money__convert (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money._copy (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money._setValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.apply (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.copy (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.exchange (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.get (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.getCurrency (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.getNegative (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.getPositive (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.getShortage (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.getSignValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.hasMoney (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.isCompound (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.isDefined (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.isSet (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.items (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.iterallitems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.iteritems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.makeFrom (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.makeMoney (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.replace (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.replaceAll (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.toAbs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.toDict (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.toDictsList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.toNonNegative (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Money.toSignDict (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Money.bpcoin (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Money.credits (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Money.crystal (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Money.currencies (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Money.equipCoin (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Money.eventCoin (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Money — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Money.gold (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.RentType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.RewardName — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus._SimpleBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus._format (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.carouselFormat (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.format (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getCompensationReason (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getContext (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getDescription (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getIcon (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getIconBySize (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getIconLabel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getIconResource (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getLightViewModelData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getTooltipIcon (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getWrappedEpicBonusList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.hasIconFormat (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.isCompensation (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.isEqual (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.isShowInGUI (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.setValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.updateContext (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.SimpleBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.SimpleBonus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._buildCrew (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._compare (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._getShortInfo (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._mayPurchase (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle._sortByType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.clearCustomState (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.copyCrew (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getAnchors (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getCustomState (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getMechanics (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getOutfit (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getRentPackage (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getState (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasLockMode (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasOutfit (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasStyle (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.initCrew (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.installPostProgression (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.isGroupReady (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.mayRent (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.mayRestore (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.setCustomState (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.Vehicle.setOutfits (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.battleAbilities (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.battleBoosters (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.bonuses (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.buyPrices (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.canSell (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.canTradeIn (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.canTradeOff (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.chassis (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.clanLock (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.compactDescr (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.consumables (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.crew (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.crewIndices (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.discountPercentage (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.engine (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.fuelTank (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.fullDescription (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.groupIDs (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.gun (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasConsumables (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasCrew (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasShells (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.hasTurrets (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.health (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.icon (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.iconContour (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.iconSmall (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.iconUnique (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.invID (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isAlive (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isBroken (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isCollectible (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isCrewFull (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isDisabled (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isElite (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isEvent (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isExternalRent (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isFavorite (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isFullyElite (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isInBattle (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isInUnit (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isLocked (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isModeHidden (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isObserver (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isPremium (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isPurchased (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isRentable (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isRented (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isScout (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isSecret (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isSelected (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isSpecial (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isTelecom (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isUnique (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isWotPlus (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.isXPToTman (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.lastCrew (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.level (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.lock (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.longUserName (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.minRentDuration (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.minRentPrice (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.miscAttrs (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.modelState (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.modules (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.name (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.optDevices (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.outfits (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.postProgression (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.radio (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.rentCompensation (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.rentPackages (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.repairCost (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.restorePrice (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.role (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.roleActions (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.roleLabel (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.searchableUserName (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.settings (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.setupLayouts (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.shells (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.shortUserName (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.tags (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.turret (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.type (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.typeDescr (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.typeUserName (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.unlockedBy (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.userName (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonuses.Vehicle.xp (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonuses.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getFirstGift (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getLevel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getPurchaseDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getResearchDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus.getTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager.getBonusOffer (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager.getFirstOfferGift (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager.getRawBonusOptions (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager.isFeatureReward (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackSelectableRewardManager — INHERITS → gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus._createVehicleTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus._getRentTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus._getVehData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getCrewLevel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getRentData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getRentName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getRentType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getRentValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getUnlockModules (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getVehicle (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.getVehicleCDs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus.isRent (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus._createVehicleTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus._getBlueprintCount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus._getPrices (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus.getPrices (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus.getResources (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus.getXPs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonuses.WinbackVehicleDiscountBonus — INHERITS → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonuses — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.winback.winback_bonuses — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:12Z | runtime_introspection | Read-only REPL inventory: 463 symbols and 456 relationships.
