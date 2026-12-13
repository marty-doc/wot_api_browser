# gui.shared.gui_items.processors.challenges runtime API

- Module: gui.shared.gui_items.processors.challenges
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:14Z
- Symbols: 116
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.processors.challenges

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "ActivateChallengeProcessor", 
    "BigWorld", 
    "IChallengesController", 
    "MessageConfirmator", 
    "Money", 
    "NotificationPriorityLevel", 
    "Processor", 
    "R", 
    "RestartChallengeProcessor", 
    "SurrenderChallengeProcessor", 
    "SystemMessages", 
    "TimeFormatter", 
    "_ChallengesActionConfirmator", 
    "_ChallengesProcessor", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_settings", 
    "getServerUTCTime", 
    "makeError", 
    "makeLocalServerTime", 
    "makeSuccess", 
    "partial"
  ]
}

### gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ActivateChallengeProcessor__ACTION_TYPE", 
    "_getMessageKey", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.challenges._ChallengesProcessor"
  ]
}

### gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor._getMessageKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor"
}

### gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor"
}

### gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor"
}

### gui.shared.gui_items.processors.challenges.IChallengesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.gui_items.processors.challenges.IChallengesController.activateChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.activeChallengeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.availableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.challengesAvailableForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.getChallenge

- Kind: method
- Signature: (self, challengeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.getChallengeProgress

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.getNearestChallengeFinishTime

- Kind: method
- Signature: (self, challenges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.getSoonEndingChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.getSoonEndingChallengesForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.getSortedChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.getTimeToNearestChallengeEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.getTimeToUpdateAvailableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.isChallengeCompleted

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.isEnoughMoneyForRestart

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.iterChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.restartChallenge

- Kind: method
- Signature: (self, challengeID, isFree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.surrenderChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.IChallengesController.systemConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

### gui.shared.gui_items.processors.challenges.MessageConfirmator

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

### gui.shared.gui_items.processors.challenges.MessageConfirmator._makeMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.MessageConfirmator"
}

### gui.shared.gui_items.processors.challenges.Money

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

### gui.shared.gui_items.processors.challenges.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

### gui.shared.gui_items.processors.challenges.NotificationPriorityLevel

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

### gui.shared.gui_items.processors.challenges.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.NotificationPriorityLevel"
}

### gui.shared.gui_items.processors.challenges.Processor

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

### gui.shared.gui_items.processors.challenges.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

### gui.shared.gui_items.processors.challenges.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

### gui.shared.gui_items.processors.challenges.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

### gui.shared.gui_items.processors.challenges.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

### gui.shared.gui_items.processors.challenges.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

### gui.shared.gui_items.processors.challenges.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

### gui.shared.gui_items.processors.challenges.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

### gui.shared.gui_items.processors.challenges.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

### gui.shared.gui_items.processors.challenges.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

### gui.shared.gui_items.processors.challenges.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

### gui.shared.gui_items.processors.challenges.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

### gui.shared.gui_items.processors.challenges.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

### gui.shared.gui_items.processors.challenges.RestartChallengeProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_RestartChallengeProcessor__ACTION_TYPE", 
    "_getMessageKey", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.challenges._ChallengesProcessor"
  ]
}

### gui.shared.gui_items.processors.challenges.RestartChallengeProcessor._getMessageKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.RestartChallengeProcessor"
}

### gui.shared.gui_items.processors.challenges.RestartChallengeProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.RestartChallengeProcessor"
}

### gui.shared.gui_items.processors.challenges.RestartChallengeProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.RestartChallengeProcessor"
}

### gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SurrenderChallengeProcessor__ACTION_TYPE", 
    "_getMessageKey", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.challenges._ChallengesProcessor"
  ]
}

### gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor._getMessageKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor"
}

### gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor"
}

### gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor"
}

### gui.shared.gui_items.processors.challenges.TimeFormatter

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

### gui.shared.gui_items.processors.challenges.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

### gui.shared.gui_items.processors.challenges.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

### gui.shared.gui_items.processors.challenges.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

### gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

### gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

### gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

### gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

### gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

### gui.shared.gui_items.processors.challenges.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

### gui.shared.gui_items.processors.challenges.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

### gui.shared.gui_items.processors.challenges.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

### gui.shared.gui_items.processors.challenges.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

### gui.shared.gui_items.processors.challenges._ChallengesActionConfirmator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_gfMakeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.MessageConfirmator"
  ]
}

### gui.shared.gui_items.processors.challenges._ChallengesActionConfirmator._gfMakeMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges._ChallengesActionConfirmator"
}

### gui.shared.gui_items.processors.challenges._ChallengesProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_challengesCtrl", 
    "_errorHandler", 
    "_getMessageKey", 
    "_makeError"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.challenges._ChallengesProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges._ChallengesProcessor"
}

### gui.shared.gui_items.processors.challenges._ChallengesProcessor._getMessageKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges._ChallengesProcessor"
}

### gui.shared.gui_items.processors.challenges._ChallengesProcessor._makeError

- Kind: method
- Signature: (self, errStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.challenges._ChallengesProcessor"
}

### gui.shared.gui_items.processors.challenges.getServerUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.challenges.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.challenges.makeLocalServerTime

- Kind: function
- Signature: (serverTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.challenges.makeSuccess

- Kind: function
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.challenges.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor._getMessageKey (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor — INHERITS → gui.shared.gui_items.processors.challenges._ChallengesProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.IChallengesController.getChallenge (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_PROPERTY → gui.shared.gui_items.processors.challenges.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_PROPERTY → gui.shared.gui_items.processors.challenges.IChallengesController.isEnabled (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.IChallengesController — DECLARES_PROPERTY → gui.shared.gui_items.processors.challenges.IChallengesController.systemConfig (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.IChallengesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.MessageConfirmator — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.MessageConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.MessageConfirmator — INHERITS → gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.get (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.items (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.challenges.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.challenges.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.challenges.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.challenges.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.challenges.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.challenges.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.Money — DECLARES_PROPERTY → gui.shared.gui_items.processors.challenges.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.NotificationPriorityLevel — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.RestartChallengeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.RestartChallengeProcessor._getMessageKey (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.RestartChallengeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.RestartChallengeProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.RestartChallengeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.RestartChallengeProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.RestartChallengeProcessor — INHERITS → gui.shared.gui_items.processors.challenges._ChallengesProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor._getMessageKey (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor — INHERITS → gui.shared.gui_items.processors.challenges._ChallengesProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter — DECLARES_METHOD → gui.shared.gui_items.processors.challenges.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges._ChallengesActionConfirmator — DECLARES_METHOD → gui.shared.gui_items.processors.challenges._ChallengesActionConfirmator._gfMakeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges._ChallengesActionConfirmator — INHERITS → gui.shared.gui_items.processors.plugins.MessageConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges._ChallengesProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges._ChallengesProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges._ChallengesProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges._ChallengesProcessor._getMessageKey (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges._ChallengesProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.challenges._ChallengesProcessor._makeError (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges._ChallengesProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.challenges — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.shared.gui_items.processors.challenges — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.challenges — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:14Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 115 relationships.
