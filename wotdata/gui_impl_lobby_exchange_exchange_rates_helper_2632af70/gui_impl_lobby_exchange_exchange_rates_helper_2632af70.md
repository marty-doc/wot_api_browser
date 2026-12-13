# gui.impl.lobby.exchange.exchange_rates_helper runtime API

- Module: gui.impl.lobby.exchange.exchange_rates_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:00Z
- Symbols: 140
- Resources: 0

## Runtime symbols

### gui.impl.lobby.exchange.exchange_rates_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "AccountSettings", 
    "Currency", 
    "DISCOUNT_ANIMATION_TIME", 
    "DiscountPresentation", 
    "EXCHANGE_GOLD_RATE_DISCOUNT_ANIMATION_SHOWED", 
    "EXCHANGE_NAME_TO_GAME_PARAM_NAME", 
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "EXCHANGE_RATE_NAME_TO_CURRENCIES", 
    "EXCHANGE_RATE_TO_UI_KEY", 
    "EXCHANGE_XP_RATE_DISCOUNT_ANIMATION_SHOWED", 
    "ExchangeDiscountType", 
    "ExchangeRate", 
    "IExchangeRateWithDiscounts", 
    "IExchangeRatesWithDiscountsProvider", 
    "IGuiLoader", 
    "IItemsCache", 
    "MAX_DISCOUNT_VALUE", 
    "MAX_SHOW_DISCOUNTS_INDEX", 
    "NEED_ITEMS_TYPE_TO_EXCHANGE_RATE", 
    "R", 
    "SM_TYPE", 
    "_getDiscountUID", 
    "_isDiscountViewed", 
    "_setDiscountViewed", 
    "backport", 
    "calculateMaxPossibleFreeXp", 
    "convertGoldToGuiLimit", 
    "convertToGuiLimit", 
    "createSystemExchangeNotification", 
    "dependency", 
    "fillAllDiscountsModel", 
    "getAllLimitedDiscountsAmount", 
    "getCurrentTime", 
    "getExchangeRate", 
    "getRateNameFromCurrencies", 
    "getShowFormatRate", 
    "handleAndRoundStepperInput", 
    "handleUserValuesInput", 
    "isDiscountViewed", 
    "isExperienceTranslationRateDiscountViewed", 
    "isGoldExchangeRateDiscountViewed", 
    "makeI18nSuccess", 
    "setDiscountViewed", 
    "showAllPersonalDiscountsWindow", 
    "sortExchangeRatesDiscounts", 
    "time_utils", 
    "typing"
  ]
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

### gui.impl.lobby.exchange.exchange_rates_helper.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### gui.impl.lobby.exchange.exchange_rates_helper.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.Currency"
}

### gui.impl.lobby.exchange.exchange_rates_helper.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.Currency"
}

### gui.impl.lobby.exchange.exchange_rates_helper.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.Currency"
}

### gui.impl.lobby.exchange.exchange_rates_helper.DISCOUNT_ANIMATION_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "exchangeRate", 
    "getExchangeRateType", 
    "getSelectedAmountOfDiscount", 
    "getWholeAmountOfDiscount", 
    "setSelectedAmountOfDiscount", 
    "setWholeAmountOfDiscount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation"
}

### gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.exchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation"
}

### gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.getExchangeRateType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation"
}

### gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.getSelectedAmountOfDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation"
}

### gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.getWholeAmountOfDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation"
}

### gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.setSelectedAmountOfDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation"
}

### gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.setWholeAmountOfDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation"
}

### gui.impl.lobby.exchange.exchange_rates_helper.EXCHANGE_GOLD_RATE_DISCOUNT_ANIMATION_SHOWED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.exchange.exchange_rates_helper.EXCHANGE_RATE_FREE_XP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.exchange.exchange_rates_helper.EXCHANGE_RATE_GOLD_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.exchange.exchange_rates_helper.EXCHANGE_XP_RATE_DISCOUNT_ANIMATION_SHOWED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.exchange.exchange_rates_helper.ExchangeDiscountType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "LIMITED", 
    "UNLIMITED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ExchangeRate(goldRateValue, resourceRateValue)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "goldRateValue", 
    "resourceRateValue"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate"
}

### gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExchangeRate object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate"
}

### gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExchangeRate object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate"
}

### gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate.goldRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate"
}

### gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate.resourceRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "bestPersonalDiscount", 
    "commonServerDiscountRate", 
    "discountInfo", 
    "discountRate", 
    "exchangeDiscountPercent", 
    "fini", 
    "init", 
    "isDiscountAvailable", 
    "unlimitedDiscountRate", 
    "unlimitedRateAfterMainDiscount"
  ], 
  "bases": [
    "skeletons.gui.game_control.IExchangeRate", 
    "skeletons.gui.game_control.IExchangeRateWithDiscountsOperations"
  ]
}

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.bestPersonalDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.commonServerDiscountRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.discountInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.discountRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.exchangeDiscountPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.isDiscountAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.unlimitedDiscountRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.unlimitedRateAfterMainDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "exchange", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider.exchange

- Kind: method
- Signature: (self, currency, toCurrency, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider.get

- Kind: method
- Signature: (self, rateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider.goldToCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache"
}

### gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache"
}

### gui.impl.lobby.exchange.exchange_rates_helper.MAX_SHOW_DISCOUNTS_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.exchange.exchange_rates_helper._getDiscountUID

- Kind: function
- Signature: (discount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper._isDiscountViewed

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper._setDiscountViewed

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.calculateMaxPossibleFreeXp

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.convertGoldToGuiLimit

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.convertToGuiLimit

- Kind: function
- Signature: (discount, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.createSystemExchangeNotification

- Kind: function
- Signature: (discounts, goldAmount, defaultRate, baseRate, isPersonalUnlimRate, exchangeType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.fillAllDiscountsModel

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.getAllLimitedDiscountsAmount

- Kind: function
- Signature: (allDiscounts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.getCurrentTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.getExchangeRate

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.getRateNameFromCurrencies

- Kind: function
- Signature: (currencies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.getShowFormatRate

- Kind: function
- Signature: (discount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.handleAndRoundStepperInput

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.handleUserValuesInput

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.isDiscountViewed

- Kind: function
- Signature: (discountType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.isExperienceTranslationRateDiscountViewed

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.isGoldExchangeRateDiscountViewed

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.makeI18nSuccess

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.setDiscountViewed

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.showAllPersonalDiscountsWindow

- Kind: function
- Signature: (exchangeRateType, selectedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.exchange_rates_helper.sortExchangeRatesDiscounts

- Kind: function
- Signature: (discountsInfo)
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

- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.Currency — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.Currency — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.Currency — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation._initialize (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.getExchangeRateType (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.getSelectedAmountOfDiscount (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.getWholeAmountOfDiscount (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.setSelectedAmountOfDiscount (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.setWholeAmountOfDiscount (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.exchangeRate (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.ExchangeDiscountType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate._asdict (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate._make (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate._replace (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate.goldRateValue (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate.resourceRateValue (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.fini (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.init (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.isDiscountAvailable (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.bestPersonalDiscount (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.commonServerDiscountRate (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.discountInfo (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.discountRate (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.exchangeDiscountPercent (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.unlimitedDiscountRate (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.unlimitedRateAfterMainDiscount (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts — INHERITS → skeletons.gui.game_control.IExchangeRate (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts — INHERITS → skeletons.gui.game_control.IExchangeRateWithDiscountsOperations (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache — DECLARES_METHOD → gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.exchange.exchange_rates_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.exchange.exchange_rates_helper — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.exchange.exchange_rates_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:58:56Z | runtime_introspection | Read-only REPL inventory: 140 symbols and 116 relationships.
- 2026-12-13T12:24:00Z | runtime_introspection | Read-only REPL inventory: 140 symbols and 116 relationships.
