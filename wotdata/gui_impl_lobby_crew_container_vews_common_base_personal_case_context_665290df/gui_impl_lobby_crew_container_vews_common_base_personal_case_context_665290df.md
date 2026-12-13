# gui.impl.lobby.crew.container_vews.common.base_personal_case_context runtime API

- Module: gui.impl.lobby.crew.container_vews.common.base_personal_case_context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:30Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BasePersonalCaseContext", 
    "Currency", 
    "ISpecialSoundCtrl", 
    "ItemPrice", 
    "Money", 
    "TankmanContext", 
    "dependency", 
    "getSpecialVoiceTag", 
    "typing"
  ]
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_getRetrainPrice", 
    "_getUniqueVoiceoverParams", 
    "_retrainPrice", 
    "_specialSounds", 
    "_voiceoverParams", 
    "retrainPrice", 
    "tankmanCurrentVehicle", 
    "tankmanNativeVehicle", 
    "update", 
    "voiceoverParams"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.TankmanContext"
  ]
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext._getRetrainPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext._getUniqueVoiceoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.retrainPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.tankmanCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.tankmanNativeVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.update

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.voiceoverParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency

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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.arenaMusicSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.checkTagForSpecialVoice

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.setPlayerVehicle

- Kind: method
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.specialVoice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money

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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_tankman", 
    "_tankmanCurrentVehicle", 
    "_tankmanID", 
    "_tankmanNativeVehicle", 
    "tankman", 
    "tankmanID", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.ContextBase"
  ]
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.tankmanID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.update

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.getSpecialVoiceTag

- Kind: function
- Signature: (tankman, specialSoundCtrl)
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

- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext._getRetrainPrice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext._getUniqueVoiceoverParams (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.retrainPrice (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.tankmanCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.tankmanNativeVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.voiceoverParams (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext — INHERITS → gui.impl.lobby.container_views.base.context.TankmanContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getCurrency (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.isDefined (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.defPrice (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.price (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._Money__convert (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._copy (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._setValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.apply (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.copy (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.exchange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.get (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getCurrency (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getNegative (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getPositive (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getShortage (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getSignValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.hasMoney (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isCompound (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isDefined (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isSet (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.items (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.iterallitems (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.iteritems (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeFrom (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeMoney (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.replace (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.replaceAll (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toAbs (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toDict (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toDictsList (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toNonNegative (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toSignDict (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.bpcoin (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.credits (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.crystal (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.currencies (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.equipCoin (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.eventCoin (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.gold (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.tankmanID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext — INHERITS → gui.impl.lobby.container_views.base.context.ContextBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:55:32Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 75 relationships.
- 2026-12-13T12:23:30Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 75 relationships.
