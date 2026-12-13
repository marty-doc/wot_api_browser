# open_bundle.gui.shared.gui_items.processors.processors runtime API

- Module: open_bundle.gui.shared.gui_items.processors.processors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:03Z
- Symbols: 134
- Resources: 0

## Runtime symbols

### open_bundle.gui.shared.gui_items.processors.processors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "BigWorld", 
    "Currency", 
    "GFNotificationTemplates", 
    "IAchievements20EarningController", 
    "IGuiLoader", 
    "IOpenBundleController", 
    "MessageConfirmator", 
    "Money", 
    "NotificationPriorityLevel", 
    "OpenBundleAchievesFormatter", 
    "ProcessNextStepProcessor", 
    "Processor", 
    "R", 
    "SystemMessages", 
    "TimeFormatter", 
    "ZERO_MONEY", 
    "_ProcessNextStepConfirmator", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_settings", 
    "getServerUTCTime", 
    "getTextResource", 
    "makeError", 
    "makeLocalServerTime", 
    "partial", 
    "plugins", 
    "pushGFNotification", 
    "viewvalues"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.Currency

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

### open_bundle.gui.shared.gui_items.processors.processors.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Currency"
}

### open_bundle.gui.shared.gui_items.processors.processors.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Currency"
}

### open_bundle.gui.shared.gui_items.processors.processors.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Currency"
}

### open_bundle.gui.shared.gui_items.processors.processors.GFNotificationTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "SPECIAL_REWARDS_NOTIFICATION", 
    "START_NOTIFICATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "pause", 
    "resume"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController.pause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader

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

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_makeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator._makeMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money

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

### open_bundle.gui.shared.gui_items.processors.processors.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel"
}

### open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BULLET", 
    "_processTankmanToken", 
    "_processTokens", 
    "formatData", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter._processTankmanToken

- Kind: method
- Signature: (cls, tokenName, tokenData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter"
}

### open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter"
}

### open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter.formatData

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter"
}

### open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter"
}

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ProcessNextStepProcessor__achievements", 
    "_ProcessNextStepProcessor__getCompensationValue", 
    "_ProcessNextStepProcessor__giuLoader", 
    "_ProcessNextStepProcessor__openBundle", 
    "_ProcessNextStepProcessor__preformatCompensationValue", 
    "_ProcessNextStepProcessor__pushCommonNotification", 
    "_ProcessNextStepProcessor__pushUnicNotification", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__getCompensationValue

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor"
}

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__preformatCompensationValue

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor"
}

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__pushCommonNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor"
}

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__pushUnicNotification

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor"
}

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor"
}

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor"
}

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor"
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

### open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_confirm", 
    "_gfMakeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.MessageConfirmator"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator"
}

### open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator._gfMakeMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator"
}

### open_bundle.gui.shared.gui_items.processors.processors.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.shared.gui_items.processors.processors.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.shared.gui_items.processors.processors.getServerUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.shared.gui_items.processors.processors.getTextResource

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.shared.gui_items.processors.processors.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.shared.gui_items.processors.processors.makeLocalServerTime

- Kind: function
- Signature: (serverTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.shared.gui_items.processors.processors.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.pushGFNotification

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.shared.gui_items.processors.processors.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- open_bundle.gui.shared.gui_items.processors.processors.Currency — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Currency.convertExternal (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Currency — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Currency.currencyExternalName (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Currency — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Currency.currencyInternalName (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.GFNotificationTemplates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController.pause (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController.resume (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.fini (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.init (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.entitiesFactory (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.formatters (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.layoutManager (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.resourceManager (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.scale (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.systemLocale (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.tutorial (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.uiLogger (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.windowsManager (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator._makeMeta (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator — INHERITS → gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money._Money__convert (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money._copy (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money._setValue (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.apply (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.copy (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.exchange (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.extractMoneyDict (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.get (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.getCurrency (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.getNegative (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.getPositive (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.getSetCurrencies (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.getShortage (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.getSignValue (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.hasMoney (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.isCompound (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.isCurrencyDefined (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.isDefined (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.isSet (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.items (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.iterallitems (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.iteritems (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.makeFrom (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.makeFromMoneyTuple (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.makeMoney (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.replace (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.replaceAll (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.toAbs (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.toDict (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.toDictsList (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.toMoneyTuple (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.toNonNegative (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.toSignDict (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.Money.bpcoin (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.Money.credits (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.Money.crystal (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.Money.currencies (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.Money.equipCoin (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.Money.eventCoin (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.Money.gold (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter._processTankmanToken (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter._processTokens (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter.formatData (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__getCompensationValue (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__preformatCompensationValue (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__pushCommonNotification (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__pushUnicNotification (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._errorHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._request (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._successHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor._Processor__confirm (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor._Processor__validate (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor._errorHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor._getResCodeHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor._lockedVehicleHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor._request (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor._response (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor._successHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor.addPlugin (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor.addPlugins (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor.getPluginsByType (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor.request (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator._confirm (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator._gfMakeMeta (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator — INHERITS → gui.shared.gui_items.processors.plugins.MessageConfirmator (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors — IMPORTS → BigWorld (Runtime module namespace reference)
- open_bundle.gui.shared.gui_items.processors.processors — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- open_bundle.gui.shared.gui_items.processors.processors — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- open_bundle.gui.shared.gui_items.processors.processors — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- open_bundle.gui.shared.gui_items.processors.processors — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:03Z | runtime_introspection | Read-only REPL inventory: 134 symbols and 130 relationships.
