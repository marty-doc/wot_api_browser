# gui.shared.gui_items.processors.tankman runtime API

- Module: gui.shared.gui_items.processors.tankman
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:17Z
- Symbols: 191
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.processors.tankman

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "AutoReturnValidator", 
    "BaseBookConvertingFormatter", 
    "BigWorld", 
    "CURRENCY_TO_SM_TYPE", 
    "CrewSkinEquip", 
    "CrewSkinUnequip", 
    "CrewSkinsProcessorBase", 
    "Currency", 
    "GroupedRequestProcessor", 
    "IItemsCache", 
    "IRestoreController", 
    "ItemProcessor", 
    "Money", 
    "NO_SLOT", 
    "NotificationPriorityLevel", 
    "Processor", 
    "QuickServiceTankmanEquip", 
    "R", 
    "ResetAllTankmenSkills", 
    "SKILL_INDICES", 
    "SM_TYPE", 
    "SystemMessages", 
    "Tankman", 
    "TankmanAddSkill", 
    "TankmanAddSkills", 
    "TankmanAutoReturn", 
    "TankmanChangePassport", 
    "TankmanChangeRole", 
    "TankmanDismiss", 
    "TankmanDropSkills", 
    "TankmanEquip", 
    "TankmanFreeToOwnXpConvertor", 
    "TankmanRecruit", 
    "TankmanRecruitAndEquip", 
    "TankmanRestore", 
    "TankmanRetraining", 
    "TankmanReturn", 
    "TankmanTokenRecruit", 
    "TankmanUnload", 
    "TankmenJunkConverter", 
    "TransferTankmanXP", 
    "_getFinancialTransactionSysMsgType", 
    "_getRecruitPrice", 
    "_getSysMsgType", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatPrice", 
    "formatPriceValue", 
    "getRoleUserName", 
    "getTankmanSkill", 
    "getTankmenRestoreInfo", 
    "logging", 
    "makeError", 
    "makeHtmlString", 
    "makeI18nError", 
    "makeI18nSuccess", 
    "makeIntCompactDescrByID", 
    "makeSuccess", 
    "plugins", 
    "tankmen", 
    "viewvalues"
  ]
}

### gui.shared.gui_items.processors.tankman.AutoReturnValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "getCrewData"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### gui.shared.gui_items.processors.tankman.AutoReturnValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.AutoReturnValidator"
}

### gui.shared.gui_items.processors.tankman.AutoReturnValidator.getCrewData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.AutoReturnValidator"
}

### gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BaseBookConvertingFormatter__crewBooks", 
    "getTextMessage", 
    "setCrewBooks", 
    "sortCrewBooks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter.getTextMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter"
}

### gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter.setCrewBooks

- Kind: method
- Signature: (self, crewBooks, itemsCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter"
}

### gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter.sortCrewBooks

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter"
}

### gui.shared.gui_items.processors.tankman.CrewSkinEquip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase"
  ]
}

### gui.shared.gui_items.processors.tankman.CrewSkinEquip._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.CrewSkinEquip"
}

### gui.shared.gui_items.processors.tankman.CrewSkinUnequip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase"
  ]
}

### gui.shared.gui_items.processors.tankman.CrewSkinUnequip._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.CrewSkinUnequip"
}

### gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase"
}

### gui.shared.gui_items.processors.tankman.Currency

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

### gui.shared.gui_items.processors.tankman.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Currency"
}

### gui.shared.gui_items.processors.tankman.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Currency"
}

### gui.shared.gui_items.processors.tankman.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Currency"
}

### gui.shared.gui_items.processors.tankman.GroupedRequestProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_lockedVehicleHandler", 
    "_makeErrorData", 
    "_makeSuccessData", 
    "_request", 
    "_response"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.GroupedRequestProcessor"
}

### gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._makeErrorData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.GroupedRequestProcessor"
}

### gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._makeSuccessData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.GroupedRequestProcessor"
}

### gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.GroupedRequestProcessor"
}

### gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.GroupedRequestProcessor"
}

### gui.shared.gui_items.processors.tankman.IItemsCache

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

### gui.shared.gui_items.processors.tankman.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.IItemsCache"
}

### gui.shared.gui_items.processors.tankman.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.IItemsCache"
}

### gui.shared.gui_items.processors.tankman.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.IItemsCache"
}

### gui.shared.gui_items.processors.tankman.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.IItemsCache"
}

### gui.shared.gui_items.processors.tankman.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.IItemsCache"
}

### gui.shared.gui_items.processors.tankman.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.IItemsCache"
}

### gui.shared.gui_items.processors.tankman.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.IItemsCache"
}

### gui.shared.gui_items.processors.tankman.IRestoreController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "onRestoreChangeNotify", 
    "onTankmenBufferUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.gui_items.processors.tankman.IRestoreController.getDismissedTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.IRestoreController"
}

### gui.shared.gui_items.processors.tankman.IRestoreController.getMaxTankmenBufferLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.IRestoreController"
}

### gui.shared.gui_items.processors.tankman.IRestoreController.getTankmenBeingDeleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.IRestoreController"
}

### gui.shared.gui_items.processors.tankman.IRestoreController.getTankmenDeletedBySelling

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.IRestoreController"
}

### gui.shared.gui_items.processors.tankman.ItemProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_response"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.tankman.ItemProcessor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.ItemProcessor"
}

### gui.shared.gui_items.processors.tankman.Money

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

### gui.shared.gui_items.processors.tankman.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

### gui.shared.gui_items.processors.tankman.NO_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.processors.tankman.NotificationPriorityLevel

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

### gui.shared.gui_items.processors.tankman.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.NotificationPriorityLevel"
}

### gui.shared.gui_items.processors.tankman.Processor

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

### gui.shared.gui_items.processors.tankman.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

### gui.shared.gui_items.processors.tankman.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

### gui.shared.gui_items.processors.tankman.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

### gui.shared.gui_items.processors.tankman.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

### gui.shared.gui_items.processors.tankman.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

### gui.shared.gui_items.processors.tankman.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

### gui.shared.gui_items.processors.tankman.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

### gui.shared.gui_items.processors.tankman.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

### gui.shared.gui_items.processors.tankman.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

### gui.shared.gui_items.processors.tankman.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

### gui.shared.gui_items.processors.tankman.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

### gui.shared.gui_items.processors.tankman.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

### gui.shared.gui_items.processors.tankman.QuickServiceTankmanEquip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.tankman.TankmanEquip"
  ]
}

### gui.shared.gui_items.processors.tankman.QuickServiceTankmanEquip._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.QuickServiceTankmanEquip"
}

### gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ResetAllTankmenSkills__PREFIX", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills"
}

### gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills"
}

### gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills"
}

### gui.shared.gui_items.processors.tankman.TankmanAddSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmanAddSkill._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAddSkill"
}

### gui.shared.gui_items.processors.tankman.TankmanAddSkill._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAddSkill"
}

### gui.shared.gui_items.processors.tankman.TankmanAddSkill._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAddSkill"
}

### gui.shared.gui_items.processors.tankman.TankmanAddSkills

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TankmanAddSkills__getSysMsgKey", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmanAddSkills._TankmanAddSkills__getSysMsgKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAddSkills"
}

### gui.shared.gui_items.processors.tankman.TankmanAddSkills._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAddSkills"
}

### gui.shared.gui_items.processors.tankman.TankmanAddSkills._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAddSkills"
}

### gui.shared.gui_items.processors.tankman.TankmanAddSkills._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAddSkills"
}

### gui.shared.gui_items.processors.tankman.TankmanAutoReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.tankman.TankmanReturn"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmanAutoReturn._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAutoReturn"
}

### gui.shared.gui_items.processors.tankman.TankmanAutoReturn._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAutoReturn"
}

### gui.shared.gui_items.processors.tankman.TankmanChangePassport

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TankmanChangePassport__hasUniqueData", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmanChangePassport._TankmanChangePassport__hasUniqueData

- Kind: method
- Signature: (cls, tankman, firstNameID, lastNameID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanChangePassport"
}

### gui.shared.gui_items.processors.tankman.TankmanChangePassport._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanChangePassport"
}

### gui.shared.gui_items.processors.tankman.TankmanChangePassport._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanChangePassport"
}

### gui.shared.gui_items.processors.tankman.TankmanChangePassport._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanChangePassport"
}

### gui.shared.gui_items.processors.tankman.TankmanChangeRole

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_errorHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmanChangeRole._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanChangeRole"
}

### gui.shared.gui_items.processors.tankman.TankmanDismiss

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler", 
    "restore"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmanDismiss._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanDismiss"
}

### gui.shared.gui_items.processors.tankman.TankmanDismiss._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanDismiss"
}

### gui.shared.gui_items.processors.tankman.TankmanDismiss._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanDismiss"
}

### gui.shared.gui_items.processors.tankman.TankmanDropSkills

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TankmanDropSkills__getTankmanSysMsgType", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmanDropSkills._TankmanDropSkills__getTankmanSysMsgType

- Kind: method
- Signature: (self, dropSkillCostIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanDropSkills"
}

### gui.shared.gui_items.processors.tankman.TankmanDropSkills._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanDropSkills"
}

### gui.shared.gui_items.processors.tankman.TankmanDropSkills._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanDropSkills"
}

### gui.shared.gui_items.processors.tankman.TankmanDropSkills._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanDropSkills"
}

### gui.shared.gui_items.processors.tankman.TankmanEquip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmanEquip._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanEquip"
}

### gui.shared.gui_items.processors.tankman.TankmanEquip._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanEquip"
}

### gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor"
}

### gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor"
}

### gui.shared.gui_items.processors.tankman.TankmanRecruit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmanRecruit._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRecruit"
}

### gui.shared.gui_items.processors.tankman.TankmanRecruit._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRecruit"
}

### gui.shared.gui_items.processors.tankman.TankmanRecruit._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRecruit"
}

### gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TankmanRecruitAndEquip__getSysMsgPrefix", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip._TankmanRecruitAndEquip__getSysMsgPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip"
}

### gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip"
}

### gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip"
}

### gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip"
}

### gui.shared.gui_items.processors.tankman.TankmanRestore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmanRestore._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRestore"
}

### gui.shared.gui_items.processors.tankman.TankmanRestore._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRestore"
}

### gui.shared.gui_items.processors.tankman.TankmanRetraining

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TankmanRetraining__sysMessagePrefix", 
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmanRetraining._TankmanRetraining__sysMessagePrefix

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRetraining"
}

### gui.shared.gui_items.processors.tankman.TankmanRetraining._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRetraining"
}

### gui.shared.gui_items.processors.tankman.TankmanRetraining._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRetraining"
}

### gui.shared.gui_items.processors.tankman.TankmanReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler", 
    "vehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmanReturn._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanReturn"
}

### gui.shared.gui_items.processors.tankman.TankmanReturn._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanReturn"
}

### gui.shared.gui_items.processors.tankman.TankmanReturn._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanReturn"
}

### gui.shared.gui_items.processors.tankman.TankmanReturn.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanReturn"
}

### gui.shared.gui_items.processors.tankman.TankmanTokenRecruit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmanTokenRecruit._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanTokenRecruit"
}

### gui.shared.gui_items.processors.tankman.TankmanTokenRecruit._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanTokenRecruit"
}

### gui.shared.gui_items.processors.tankman.TankmanTokenRecruit._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanTokenRecruit"
}

### gui.shared.gui_items.processors.tankman.TankmanUnload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TankmanUnload__sysMsgPrefix", 
    "_TankmanUnload__tmanQuantity", 
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmanUnload._TankmanUnload__sysMsgPrefix

- Kind: method
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanUnload"
}

### gui.shared.gui_items.processors.tankman.TankmanUnload._TankmanUnload__tmanQuantity

- Kind: method
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanUnload"
}

### gui.shared.gui_items.processors.tankman.TankmanUnload._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanUnload"
}

### gui.shared.gui_items.processors.tankman.TankmanUnload._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanUnload"
}

### gui.shared.gui_items.processors.tankman.TankmenJunkConverter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.tankman.TankmenJunkConverter._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmenJunkConverter"
}

### gui.shared.gui_items.processors.tankman.TankmenJunkConverter._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmenJunkConverter"
}

### gui.shared.gui_items.processors.tankman.TankmenJunkConverter._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmenJunkConverter"
}

### gui.shared.gui_items.processors.tankman.TransferTankmanXP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor", 
    "gui.shared.gui_items.Tankman.BaseBookConvertingFormatter"
  ]
}

### gui.shared.gui_items.processors.tankman.TransferTankmanXP._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TransferTankmanXP"
}

### gui.shared.gui_items.processors.tankman.TransferTankmanXP._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TransferTankmanXP"
}

### gui.shared.gui_items.processors.tankman.TransferTankmanXP._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.tankman.TransferTankmanXP"
}

### gui.shared.gui_items.processors.tankman._getFinancialTransactionSysMsgType

- Kind: function
- Signature: (price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.tankman._getRecruitPrice

- Kind: function
- Signature: (tmanCostTypeIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.tankman._getSysMsgType

- Kind: function
- Signature: (price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.tankman._logger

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

### gui.shared.gui_items.processors.tankman.formatPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.tankman.formatPriceValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.tankman.getRoleUserName

- Kind: function
- Signature: (role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.tankman.getTankmanSkill

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.tankman.getTankmenRestoreInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.tankman.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.tankman.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.tankman.makeI18nError

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.tankman.makeI18nSuccess

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.tankman.makeIntCompactDescrByID

- Kind: function
- Signature: (itemTypeName, nationID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.tankman.makeSuccess

- Kind: function
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.tankman.viewvalues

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

- gui.shared.gui_items.processors.tankman.AutoReturnValidator — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.AutoReturnValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.AutoReturnValidator — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.AutoReturnValidator.getCrewData (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.AutoReturnValidator — INHERITS → gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter.getTextMessage (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter.setCrewBooks (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter.sortCrewBooks (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.CrewSkinEquip — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.CrewSkinEquip._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.CrewSkinEquip — INHERITS → gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.CrewSkinUnequip — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.CrewSkinUnequip._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.CrewSkinUnequip — INHERITS → gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.Currency — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Currency — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Currency — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.GroupedRequestProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.GroupedRequestProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._makeErrorData (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.GroupedRequestProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._makeSuccessData (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.GroupedRequestProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.GroupedRequestProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.GroupedRequestProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.tankman.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.tankman.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.tankman.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.IRestoreController — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.IRestoreController — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.IRestoreController — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.IRestoreController — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.IRestoreController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.ItemProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.ItemProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.ItemProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.get (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.items (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.tankman.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.tankman.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.tankman.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.tankman.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.tankman.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.tankman.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.tankman.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.NotificationPriorityLevel — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.QuickServiceTankmanEquip — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.QuickServiceTankmanEquip._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.QuickServiceTankmanEquip — INHERITS → gui.shared.gui_items.processors.tankman.TankmanEquip (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanAddSkills — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanAddSkills._TankmanAddSkills__getSysMsgKey (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAddSkills — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanAddSkills._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAddSkills — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanAddSkills._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAddSkills — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanAddSkills._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAddSkills — INHERITS → gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanAddSkill — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanAddSkill._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAddSkill — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanAddSkill._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAddSkill — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanAddSkill._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAddSkill — INHERITS → gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanAutoReturn — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanAutoReturn._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAutoReturn — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanAutoReturn._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAutoReturn — INHERITS → gui.shared.gui_items.processors.tankman.TankmanReturn (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanChangePassport — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanChangePassport._TankmanChangePassport__hasUniqueData (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanChangePassport — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanChangePassport._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanChangePassport — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanChangePassport._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanChangePassport — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanChangePassport._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanChangePassport — INHERITS → gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanChangeRole — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanChangeRole._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanChangeRole — INHERITS → gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanDismiss — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanDismiss._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanDismiss — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanDismiss._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanDismiss — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanDismiss._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanDismiss — INHERITS → gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanDropSkills — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanDropSkills._TankmanDropSkills__getTankmanSysMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanDropSkills — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanDropSkills._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanDropSkills — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanDropSkills._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanDropSkills — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanDropSkills._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanDropSkills — INHERITS → gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanEquip — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanEquip._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanEquip — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanEquip._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanEquip — INHERITS → gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor — INHERITS → gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip._TankmanRecruitAndEquip__getSysMsgPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanRecruit — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanRecruit._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRecruit — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanRecruit._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRecruit — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanRecruit._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRecruit — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanRestore — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanRestore._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRestore — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanRestore._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRestore — INHERITS → gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanRetraining — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanRetraining._TankmanRetraining__sysMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRetraining — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanRetraining._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRetraining — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanRetraining._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRetraining — INHERITS → gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanReturn — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanReturn._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanReturn — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanReturn._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanReturn — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanReturn._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanReturn — DECLARES_PROPERTY → gui.shared.gui_items.processors.tankman.TankmanReturn.vehicle (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.TankmanReturn — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanTokenRecruit — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanTokenRecruit._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanTokenRecruit — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanTokenRecruit._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanTokenRecruit — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanTokenRecruit._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanTokenRecruit — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanUnload — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanUnload._TankmanUnload__sysMsgPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanUnload — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanUnload._TankmanUnload__tmanQuantity (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanUnload — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanUnload._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanUnload — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmanUnload._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanUnload — INHERITS → gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmenJunkConverter — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmenJunkConverter._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmenJunkConverter — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmenJunkConverter._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmenJunkConverter — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TankmenJunkConverter._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmenJunkConverter — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TransferTankmanXP — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TransferTankmanXP._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TransferTankmanXP — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TransferTankmanXP._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TransferTankmanXP — DECLARES_METHOD → gui.shared.gui_items.processors.tankman.TransferTankmanXP._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TransferTankmanXP — INHERITS → gui.shared.gui_items.Tankman.BaseBookConvertingFormatter (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TransferTankmanXP — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.tankman — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.tankman — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.shared.gui_items.processors.tankman — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.tankman — IMPORTS → gui.shared.gui_items.Tankman (Runtime module namespace reference)
- gui.shared.gui_items.processors.tankman — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors.tankman — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors.tankman — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.shared.gui_items.processors.tankman — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:17Z | runtime_introspection | Read-only REPL inventory: 191 symbols and 183 relationships.
