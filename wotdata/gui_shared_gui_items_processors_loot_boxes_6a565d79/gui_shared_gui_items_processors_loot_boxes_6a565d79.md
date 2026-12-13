# gui.shared.gui_items.processors.loot_boxes runtime API

- Module: gui.shared.gui_items.processors.loot_boxes
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:15Z
- Symbols: 174
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.processors.loot_boxes

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "AcceptLootBoxRerollProcessor", 
    "AsyncReturn", 
    "BigWorld", 
    "Currency", 
    "ILootBoxSystemController", 
    "LootBoxAchievesFormatter", 
    "LootBoxGetInfoProcessor", 
    "LootBoxOpenProcessor", 
    "LootBoxSystemAchievesFormatter", 
    "LootBoxSystemOpenProcessor", 
    "Money", 
    "NotificationPriorityLevel", 
    "Processor", 
    "REROLLABLE_BOX_OPEN_COUNT", 
    "RerollLootBoxProcessor", 
    "ResetLootBoxSystemStatisticsProcessor", 
    "ResetStatsDialog", 
    "SyncValidator", 
    "SystemMessages", 
    "TimeFormatter", 
    "ZERO_MONEY", 
    "_LootBoxAvailableValidator", 
    "_SERVER_ERROR_TEXT_PATH", 
    "_TRANSACTION_SM_TYPE_TEMPLATE", 
    "_TRANSACTION_TEXT_PATH", 
    "_getAchievesFormatter", 
    "_logger", 
    "_makeBoxOpenSuccess", 
    "_makeEventError", 
    "absolute_import", 
    "addCompensation", 
    "applyAll", 
    "backport", 
    "collectLootBoxSystemFormatter", 
    "dependency", 
    "deprecated", 
    "dialogs", 
    "getMergedBonusesFromDicts", 
    "getServerUTCTime", 
    "getTextResource", 
    "logging", 
    "makeError", 
    "makeI18nError", 
    "makeLocalServerTime", 
    "makeStopRerollTokenID", 
    "makeSuccess", 
    "plugins", 
    "preformatRewardsInfo", 
    "viewvalues", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_AcceptLootBoxRerollProcessor__lootBoxes", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.AsyncReturn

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

### gui.shared.gui_items.processors.loot_boxes.Currency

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

### gui.shared.gui_items.processors.loot_boxes.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Currency"
}

### gui.shared.gui_items.processors.loot_boxes.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Currency"
}

### gui.shared.gui_items.processors.loot_boxes.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Currency"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController"
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_extractAchievements", 
    "_processTokens"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter"
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter"
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxGetInfoProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxGetInfoProcessor._request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxGetInfoProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_LootBoxOpenProcessor__getCompensationValue", 
    "_errorHandler", 
    "_getCount", 
    "_getLootBox", 
    "_preformatCompensationValue", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._LootBoxOpenProcessor__getCompensationValue

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._getLootBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._preformatCompensationValue

- Kind: method
- Signature: (self, rewardsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BULLET", 
    "_LootBoxSystemAchievesFormatter__getLootBoxString", 
    "_LootBoxSystemAchievesFormatter__itemsCache", 
    "_processTokens", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter._LootBoxSystemAchievesFormatter__getLootBoxString

- Kind: method
- Signature: (cls, token, tokenData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter"
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter"
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter"
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LootBoxSystemOpenProcessor__lootBoxes", 
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
  ]
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.Money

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

### gui.shared.gui_items.processors.loot_boxes.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Money"
}

### gui.shared.gui_items.processors.loot_boxes.NotificationPriorityLevel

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

### gui.shared.gui_items.processors.loot_boxes.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.NotificationPriorityLevel"
}

### gui.shared.gui_items.processors.loot_boxes.Processor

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

### gui.shared.gui_items.processors.loot_boxes.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

### gui.shared.gui_items.processors.loot_boxes.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

### gui.shared.gui_items.processors.loot_boxes.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

### gui.shared.gui_items.processors.loot_boxes.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

### gui.shared.gui_items.processors.loot_boxes.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

### gui.shared.gui_items.processors.loot_boxes.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

### gui.shared.gui_items.processors.loot_boxes.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

### gui.shared.gui_items.processors.loot_boxes.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

### gui.shared.gui_items.processors.loot_boxes.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

### gui.shared.gui_items.processors.loot_boxes.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

### gui.shared.gui_items.processors.loot_boxes.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

### gui.shared.gui_items.processors.loot_boxes.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.Processor"
}

### gui.shared.gui_items.processors.loot_boxes.REROLLABLE_BOX_OPEN_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_RerollLootBoxProcessor__lootBoxes", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ResetLootBoxSystemStatisticsProcessor__dialogConfirmator", 
    "_ResetLootBoxSystemStatisticsProcessor__showResetStatsDialog", 
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor._ResetLootBoxSystemStatisticsProcessor__dialogConfirmator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor._ResetLootBoxSystemStatisticsProcessor__showResetStatsDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor"
}

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "DEFAULT_DIMMER_ALPHA", 
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_ResetStatsDialog__isEventAvailable", 
    "_ResetStatsDialog__lootBoxes", 
    "_ResetStatsDialog__onAvailabilityChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addButton", 
    "_buildButton", 
    "_buildResourcesParams", 
    "_dumpResourcesParams", 
    "_getEvents", 
    "_onAction", 
    "_onLoading", 
    "_setButtons", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._ResetStatsDialog__isEventAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._ResetStatsDialog__onAvailabilityChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._addButton

- Kind: method
- Signature: (self, monoButton)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._buildButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._buildResourcesParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._dumpResourcesParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._onAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._setButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

### gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog"
}

### gui.shared.gui_items.processors.loot_boxes.SyncValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.ProcessorPlugin"
  ]
}

### gui.shared.gui_items.processors.loot_boxes.SyncValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.SyncValidator"
}

### gui.shared.gui_items.processors.loot_boxes.SyncValidator.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.SyncValidator"
}

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter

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

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

### gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes.TimeFormatter"
}

### gui.shared.gui_items.processors.loot_boxes._LootBoxAvailableValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_lootBoxes", 
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### gui.shared.gui_items.processors.loot_boxes._LootBoxAvailableValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.loot_boxes._LootBoxAvailableValidator"
}

### gui.shared.gui_items.processors.loot_boxes._TRANSACTION_SM_TYPE_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.processors.loot_boxes._getAchievesFormatter

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes._logger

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

### gui.shared.gui_items.processors.loot_boxes._makeBoxOpenSuccess

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes._makeEventError

- Kind: function
- Signature: (errStr, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes.addCompensation

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes.applyAll

- Kind: function
- Signature: (currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes.collectLootBoxSystemFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes.deprecated

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes.getMergedBonusesFromDicts

- Kind: function
- Signature: (bonusesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes.getServerUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes.getTextResource

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes.makeI18nError

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes.makeLocalServerTime

- Kind: function
- Signature: (serverTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes.makeStopRerollTokenID

- Kind: function
- Signature: (boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes.makeSuccess

- Kind: function
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes.preformatRewardsInfo

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.loot_boxes.wg_await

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

- gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.AcceptLootBoxRerollProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.Currency — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Currency — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Currency — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_PROPERTY → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_PROPERTY → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — DECLARES_PROPERTY → gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter._extractAchievements (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter._processTokens (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.LootBoxGetInfoProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.LootBoxGetInfoProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxGetInfoProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._LootBoxOpenProcessor__getCompensationValue (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._getCount (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._getLootBox (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._preformatCompensationValue (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter._LootBoxSystemAchievesFormatter__getLootBoxString (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter._processTokens (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxSystemAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.LootBoxSystemOpenProcessor — INHERITS → gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.get (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.items (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.loot_boxes.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.loot_boxes.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.loot_boxes.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.loot_boxes.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.loot_boxes.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.loot_boxes.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.loot_boxes.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.NotificationPriorityLevel — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.RerollLootBoxProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor._ResetLootBoxSystemStatisticsProcessor__dialogConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor._ResetLootBoxSystemStatisticsProcessor__showResetStatsDialog (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetLootBoxSystemStatisticsProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._ResetStatsDialog__isEventAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._ResetStatsDialog__onAvailabilityChanged (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._addButton (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._buildButton (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._buildResourcesParams (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._dumpResourcesParams (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._getEvents (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._onAction (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._onLoading (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog._setButtons (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog — DECLARES_PROPERTY → gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog.viewModel (Runtime property descriptor)
- gui.shared.gui_items.processors.loot_boxes.ResetStatsDialog — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.SyncValidator — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.SyncValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.SyncValidator — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.SyncValidator.validate (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.SyncValidator — INHERITS → gui.shared.gui_items.processors.plugins.ProcessorPlugin (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes._LootBoxAvailableValidator — DECLARES_METHOD → gui.shared.gui_items.processors.loot_boxes._LootBoxAvailableValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.loot_boxes._LootBoxAvailableValidator — INHERITS → gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.loot_boxes — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.loot_boxes — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.loot_boxes — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.shared.gui_items.processors.loot_boxes — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.loot_boxes — IMPORTS → gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.shared.gui_items.processors.loot_boxes — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors.loot_boxes — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors.loot_boxes — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:15Z | runtime_introspection | Read-only REPL inventory: 174 symbols and 159 relationships.
