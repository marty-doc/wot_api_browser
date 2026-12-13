# gui.game_control.SoundEventChecker runtime API

- Module: gui.game_control.SoundEventChecker
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:10Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### gui.game_control.SoundEventChecker

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "Currency", 
    "IItemsCache", 
    "ISoundEventChecker", 
    "MONEY_UNDEFINED", 
    "Money", 
    "SoundEffectsId", 
    "SoundEventChecker", 
    "_EARN_MULTI_SOUNDS", 
    "_EARN_SINGLE_SOUNDS", 
    "_SPEND_MULTI_SOUNDS", 
    "_SPEND_SINGLE_SOUNDS", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "sf_lobby", 
    "viewitems"
  ]
}

### gui.game_control.SoundEventChecker.Currency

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

### gui.game_control.SoundEventChecker.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Currency"
}

### gui.game_control.SoundEventChecker.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Currency"
}

### gui.game_control.SoundEventChecker.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Currency"
}

### gui.game_control.SoundEventChecker.IItemsCache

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

### gui.game_control.SoundEventChecker.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

### gui.game_control.SoundEventChecker.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

### gui.game_control.SoundEventChecker.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

### gui.game_control.SoundEventChecker.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

### gui.game_control.SoundEventChecker.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

### gui.game_control.SoundEventChecker.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

### gui.game_control.SoundEventChecker.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

### gui.game_control.SoundEventChecker.ISoundEventChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "lockPlayingSounds", 
    "unlockPlayingSounds"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.SoundEventChecker.ISoundEventChecker.lockPlayingSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.ISoundEventChecker"
}

### gui.game_control.SoundEventChecker.ISoundEventChecker.unlockPlayingSounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.ISoundEventChecker"
}

### gui.game_control.SoundEventChecker.Money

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

### gui.game_control.SoundEventChecker.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.SoundEffectsId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "ACTIVATE_ADDITIONAL_BRIEFING", 
    "ACTIVATE_BATTLE_PAYMENTS", 
    "ACTIVATE_DEFENCE_PERIOD", 
    "ACTIVATE_EVACUATION", 
    "ACTIVATE_HEAVY_TRUCKS", 
    "ACTIVATE_MILITARY_MANEUVERS", 
    "ACTIVATE_REQUISITION", 
    "ACTIVATE_SPECIALMISSION", 
    "ACTIVATE_TACTICAL_TRAINING", 
    "BATTLE_ROOM_TIMER_ALERT", 
    "CS_ANIMATION_DIVISION_DOWN", 
    "CS_ANIMATION_DIVISION_UP", 
    "CS_ANIMATION_DIVISION_UP_ALT", 
    "CS_ANIMATION_LEAGUE_DOWN", 
    "CS_ANIMATION_LEAGUE_UP", 
    "DEACTIVATE_DEFENCE_PERIOD", 
    "DYN_SQUAD_STARTING_DYNAMIC_PLATOON", 
    "EARN_CREDITS", 
    "EARN_CREDITS_GOLD", 
    "EARN_CRYSTAL", 
    "EARN_DEFAULT_SOUND", 
    "EARN_EQUIP_COIN", 
    "EARN_EVENT_COIN", 
    "EARN_GOLD", 
    "END_BUILDING_PROCESS_POSTFIX", 
    "ENEMY_DIRECTION_HOVER", 
    "ENEMY_DIRECTION_SELECTED", 
    "FORT_CLAN_WAR_DECLARED", 
    "MY_DIRECTION_SELECTED", 
    "RUDY_DOG", 
    "SELECT_RADIAL_BUTTON", 
    "SPEND_CREDITS", 
    "SPEND_CREDITS_GOLD", 
    "SPEND_CRYSTAL", 
    "SPEND_DEFAULT_SOUND", 
    "SPEND_EVENT_COIN", 
    "SPEND_GOLD", 
    "TRANSPORT_APPROVE", 
    "TRANSPORT_ENTER", 
    "TRANSPORT_EXIT", 
    "TRANSPORT_FIRST_STEP", 
    "TRANSPORT_NEXT_STEP", 
    "_FORT_CLAN_WAR_RESULT_PREFIX", 
    "getEndBuildingProcess", 
    "getFortClanWarResult"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.SoundEventChecker.SoundEffectsId.getEndBuildingProcess

- Kind: method
- Signature: (cls, buildingID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEffectsId"
}

### gui.game_control.SoundEventChecker.SoundEffectsId.getFortClanWarResult

- Kind: method
- Signature: (cls, battleResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEffectsId"
}

### gui.game_control.SoundEventChecker.SoundEventChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_SoundEventChecker__getSoundID", 
    "_SoundEventChecker__onStatsChanged", 
    "_SoundEventChecker__playAllSounds", 
    "_SoundEventChecker__playSound", 
    "_SoundEventChecker__stop", 
    "app", 
    "itemsCache", 
    "lockPlayingSounds", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyStarted", 
    "unlockPlayingSounds"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISoundEventChecker"
  ]
}

### gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__getSoundID

- Kind: method
- Signature: (cls, currencies, singleSounds, multiSounds, defSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

### gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__onStatsChanged

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

### gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__playAllSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

### gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__playSound

- Kind: method
- Signature: (self, soundName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

### gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

### gui.game_control.SoundEventChecker.SoundEventChecker.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

### gui.game_control.SoundEventChecker.SoundEventChecker.lockPlayingSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

### gui.game_control.SoundEventChecker.SoundEventChecker.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

### gui.game_control.SoundEventChecker.SoundEventChecker.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

### gui.game_control.SoundEventChecker.SoundEventChecker.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

### gui.game_control.SoundEventChecker.SoundEventChecker.unlockPlayingSounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

### gui.game_control.SoundEventChecker.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.game_control.SoundEventChecker.sf_lobby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

### gui.game_control.SoundEventChecker.viewitems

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

- gui.game_control.SoundEventChecker.Currency — DECLARES_METHOD → gui.game_control.SoundEventChecker.Currency.convertExternal (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Currency — DECLARES_METHOD → gui.game_control.SoundEventChecker.Currency.currencyExternalName (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Currency — DECLARES_METHOD → gui.game_control.SoundEventChecker.Currency.currencyInternalName (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.SoundEventChecker.IItemsCache — DECLARES_METHOD → gui.game_control.SoundEventChecker.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.SoundEventChecker.IItemsCache — DECLARES_METHOD → gui.game_control.SoundEventChecker.IItemsCache.init (Runtime class dictionary)
- gui.game_control.SoundEventChecker.IItemsCache — DECLARES_METHOD → gui.game_control.SoundEventChecker.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.SoundEventChecker.IItemsCache — DECLARES_METHOD → gui.game_control.SoundEventChecker.IItemsCache.update (Runtime class dictionary)
- gui.game_control.SoundEventChecker.IItemsCache — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.SoundEventChecker.IItemsCache — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.IItemsCache.items (Runtime property descriptor)
- gui.game_control.SoundEventChecker.IItemsCache — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.SoundEventChecker.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.SoundEventChecker.ISoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.ISoundEventChecker.lockPlayingSounds (Runtime class dictionary)
- gui.game_control.SoundEventChecker.ISoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.ISoundEventChecker.unlockPlayingSounds (Runtime class dictionary)
- gui.game_control.SoundEventChecker.ISoundEventChecker — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money._Money__convert (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money._copy (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money._setValue (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.apply (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.copy (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.exchange (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.extractMoneyDict (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.get (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.getCurrency (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.getNegative (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.getPositive (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.getSetCurrencies (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.getShortage (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.getSignValue (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.hasMoney (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.isCompound (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.isCurrencyDefined (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.isDefined (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.isSet (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.items (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.iterallitems (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.iteritems (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.makeFrom (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.makeMoney (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.replace (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.replaceAll (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.toAbs (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.toDict (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.toDictsList (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.toMoneyTuple (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.toNonNegative (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.toSignDict (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.Money.bpcoin (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.Money.credits (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.Money.crystal (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.Money.currencies (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.Money.equipCoin (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.Money.eventCoin (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.Money.gold (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.SoundEventChecker.SoundEffectsId — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEffectsId.getEndBuildingProcess (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEffectsId — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEffectsId.getFortClanWarResult (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEffectsId — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__getSoundID (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__onStatsChanged (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__playAllSounds (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__playSound (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__stop (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker.lockPlayingSounds (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker.onDisconnected (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker.onLobbyStarted (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker.unlockPlayingSounds (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.SoundEventChecker.app (Runtime property descriptor)
- gui.game_control.SoundEventChecker.SoundEventChecker — INHERITS → skeletons.gui.game_control.ISoundEventChecker (Runtime class __bases__)
- gui.game_control.SoundEventChecker.sf_lobby — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.game_control.SoundEventChecker — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.SoundEventChecker — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:54Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 75 relationships.
- 2026-12-13T12:20:10Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 75 relationships.
