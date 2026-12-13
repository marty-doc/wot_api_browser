# gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:51Z
- Symbols: 145
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "CONTEXT_MENU_HANDLER_TYPE", 
    "EVENT_BUS_SCOPE", 
    "FileLocalCache", 
    "GUI_ITEM_TYPE", 
    "ItemSellSpec", 
    "ItemsActionsFactory", 
    "Money", 
    "REQ_CRITERIA", 
    "RES_SHOP", 
    "STORE_CONSTANTS", 
    "StorageCategoryForSellView", 
    "StorageCategoryForSellViewMeta", 
    "StorageDataProvider", 
    "VERSION", 
    "_FOR_SELL_SORT_ORDER", 
    "_SelectableDataProvider", 
    "_StorageForSellCache", 
    "_sortKey", 
    "absolute_import", 
    "createStorageDefVO", 
    "events", 
    "getAccountDatabaseID", 
    "getItemPricesVO", 
    "getShopURL", 
    "getStorageItemDescr", 
    "getStorageItemIcon", 
    "getStorageItemName", 
    "getStorageShellsData", 
    "nations", 
    "parseIntCompactDescr", 
    "showSellDialog", 
    "showShop"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.CONTEXT_MENU_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_FileLocalCache__internal", 
    "_buildLocalCachePath", 
    "_getCache", 
    "_io", 
    "_ioEnabled", 
    "_onRead", 
    "_setCache", 
    "clear", 
    "onRead", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache._buildLocalCachePath

- Kind: method
- Signature: (self, space, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache._onRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache.read

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache.write

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ItemSellSpec(typeIdx, intCD, count)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "intCD", 
    "typeIdx"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ItemSellSpec object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ItemSellSpec object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec.typeIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money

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

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4028, 
  "attribute_names": [
    "MAPS_SHOP_ARTEFACTS_180X135_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_180X135_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_180X135_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_180X135_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_BATTLEBOOSTERREPLACE_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_BATTLEBOOSTER_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_BUILTINEQUIPMENT_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_180X135_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_180X135_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_180X135_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_180X135_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_180X135_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_180X135_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_180X135_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_1_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_2_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_3_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTPLUS_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTTROPHYBASIC_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTTROPHYUPGRADED_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_180X135_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_180X135_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_180X135_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_180X135_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_180X135_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDSIGHTS", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDVENTILATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_LARGEMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_LARGEREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_LOADER_PEDANT", 
    "MAPS_SHOP_ARTEFACTS_180X135_MENTORING_LICENSE", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_180X135_NATURALCOVER", 
    "MAPS_SHOP_ARTEFACTS_180X135_QUALITYFUEL", 
    "MAPS_SHOP_ARTEFACTS_180X135_RAMMER", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_CHINA", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_CZECH", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_ITALY", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_JAPAN", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_POLAND", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_SWEDEN", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_UK", 
    "MAPS_SHOP_ARTEFACTS_180X135_RECERTIFICATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_REMOVEDRPMLIMITER", 
    "MAPS_SHOP_ARTEFACTS_180X135_SMALLMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_SMALLREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_STEREOSCOPE", 
    "MAPS_SHOP_ARTEFACTS_180X135_TURBOCHARGER", 
    "MAPS_SHOP_ARTEFACTS_360X270_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_360X270_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_360X270_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_360X270_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_360X270_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_360X270_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_360X270_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_360X270_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_360X270_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_360X270_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_360X270_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_360X270_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_360X270_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_360X270_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_360X270_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_360X270_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_360X270_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDSIGHTS", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDVENTILATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_LARGEMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_LARGEREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_LOADER_PEDANT", 
    "MAPS_SHOP_ARTEFACTS_360X270_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_360X270_NATURALCOVER", 
    "MAPS_SHOP_ARTEFACTS_360X270_QUALITYFUEL", 
    "MAPS_SHOP_ARTEFACTS_360X270_RAMMER", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_CHINA", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_CZECH", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_ITALY", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_JAPAN", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_POLAND", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_SWEDEN", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_UK", 
    "MAPS_SHOP_ARTEFACTS_360X270_RECERTIFICATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_REMOVEDRPMLIMITER", 
    "MAPS_SHOP_ARTEFACTS_360X270_SMALLMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_SMALLREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_STEREOSCOPE", 
    "MAPS_SHOP_ARTEFACTS_360X270_TURBOCHARGER", 
    "MAPS_SHOP_ARTEFACTS_600X450_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_600X450_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_600X450_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_600X450_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_600X450_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_600X450_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_600X450_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_600X450_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_600X450_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_600X450_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_600X450_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_600X450_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_600X450_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_600X450_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_600X450_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_600X450_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_600X450_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDROTATIONMECHANISM

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getArtefactIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getBoosterIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getModuleIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getShellIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getStyleIcon

- Kind: method
- Signature: (cls, size, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.hasShellIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.hasStyleIcon

- Kind: method
- Signature: (cls, size, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.hasVehicleIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.STORE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "ACTION_CARD_NORMAL_SELECT_FRAME_LABEL", 
    "ACTION_CARD_SMALL_SELECT_FRAME_LABEL", 
    "ACTION_EMPTY_LINKAGE", 
    "ALL_FILTER_NAME", 
    "ALL_KIND_FIT", 
    "ARMOR_PIERCING_CR_SHELL", 
    "ARMOR_PIERCING_SHELL", 
    "AT_SPG_FILTER_NAME", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_FILTER_VO_CLASS", 
    "BROCKEN_EXTRA_NAME", 
    "CHASSIS_MODULE_NAME", 
    "CREW_BOOKS", 
    "CREW_BOOK_FILTER_VO_CLASS", 
    "CURRENT_VEHICLE_ARTEFACT_FIT", 
    "CURRENT_VEHICLE_SHELL_FIT", 
    "ENGINE_MODULE_NAME", 
    "EQUIPMENT", 
    "EXT_FIT_ITEMS_FILTERS_VO_CLASS", 
    "FIT_ITEMS_FILTERS_VO_CLASS", 
    "FOR_BROCHURE_FIT", 
    "FOR_CREW_BOOK_FIT", 
    "FOR_CREW_FIT", 
    "FOR_EQUIPMENT_FIT", 
    "FOR_GUIDE_FIT", 
    "FOR_PERSONAL_BOOK_FIT", 
    "GUN_MODULE_NAME", 
    "HEAVY_TANK_FILTER_NAME", 
    "HIGH_EXPLOSIVE_SHELL", 
    "HOLLOW_CHARGE_SHELL", 
    "ICON_SIZE_LARGE", 
    "ICON_SIZE_MEDIUM", 
    "ICON_SIZE_SMALL", 
    "INVENTORY", 
    "INVENTORY_VEHICLE_SHELL_FIT", 
    "IN_HANGAR_EXTRA_NAME", 
    "LIGHT_TANK_FILTER_NAME", 
    "LOCKED_EXTRA_NAME", 
    "MEDIUM_TANK_FILTER_NAME", 
    "MODULE", 
    "MY_VEHICLES_ARTEFACT_FIT", 
    "MY_VEHICLES_SHELL_FIT", 
    "ON_VEHICLE_EXTRA_NAME", 
    "OPTIONAL_DEVICE", 
    "OTHER_VEHICLES_ARTEFACT_FIT", 
    "OTHER_VEHICLES_SHELL_FIT", 
    "PREMIUM_IGR_EXTRA_NAME", 
    "RADIO_MODULE_NAME", 
    "RENTALS_EXTRA_NAME", 
    "RESTORE_VEHICLE", 
    "SHELL", 
    "SHOP", 
    "SHOP_VEHICLES_FILTERS_VO_CLASS", 
    "SPG_FILTER_NAME", 
    "STORE", 
    "STORE_ACTIONS", 
    "TRADE_IN_VEHICLE", 
    "TURRET_MODULE_NAME", 
    "VEHICLE", 
    "VEHICLES_FILTERS_VO_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_StorageCategoryForSellView__onCacheResync", 
    "_StorageCategoryForSellView__onSellModule", 
    "_StorageCategoryForSellView__updateUI", 
    "_buildItems", 
    "_createDataProvider", 
    "_dispose", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "_getRequestCriteria", 
    "_getVO", 
    "_getVoList", 
    "_populate", 
    "navigateToStore", 
    "selectAll", 
    "selectItem", 
    "sellAll", 
    "sellItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StorageCategoryForSellViewMeta.StorageCategoryForSellViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._StorageCategoryForSellView__onCacheResync

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._StorageCategoryForSellView__onSellModule

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._StorageCategoryForSellView__updateUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._buildItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._createDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getItemSortKey

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getItemTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getRequestCriteria

- Kind: method
- Signature: (self, invVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getVO

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getVoList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.navigateToStore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.selectAll

- Kind: method
- Signature: (self, isSelected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.selectItem

- Kind: method
- Signature: (self, itemId, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.sellAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.sellItem

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_initS", 
    "navigateToStore", 
    "selectAll", 
    "selectItem", 
    "sellAll", 
    "sellItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.as_initS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.navigateToStore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.selectAll

- Kind: method
- Signature: (self, isSelected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.selectItem

- Kind: method
- Signature: (self, itemId, isSelected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.sellAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.sellItem

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "buildList", 
    "collection", 
    "emptyItem", 
    "fini"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider.buildList

- Kind: method
- Signature: (self, itemsVoList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_SelectableDataProvider__createVO", 
    "_SelectableDataProvider__getOriginalItemPrice", 
    "_SelectableDataProvider__updateSelectedSet", 
    "_createCache", 
    "_refreshItemsByIndexes", 
    "_refreshSingleItem", 
    "buildList", 
    "collection", 
    "fini", 
    "getSelectedItemsCount", 
    "getTotalPrice", 
    "isAllSelected", 
    "selectAll", 
    "toggleItem", 
    "writeCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._SelectableDataProvider__createVO

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._SelectableDataProvider__getOriginalItemPrice

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._SelectableDataProvider__updateSelectedSet

- Kind: method
- Signature: (self, itemVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._createCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._refreshItemsByIndexes

- Kind: method
- Signature: (self, indexes, voItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._refreshSingleItem

- Kind: method
- Signature: (self, index, itemVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.buildList

- Kind: method
- Signature: (self, itemsVoList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.getSelectedItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.getTotalPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.isAllSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.selectAll

- Kind: method
- Signature: (self, isSelected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.toggleItem

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getCache", 
    "_setCache", 
    "clear", 
    "get", 
    "set"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache.set

- Kind: method
- Signature: (self, itemsIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._sortKey

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.createStorageDefVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.getAccountDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.getItemPricesVO

- Kind: function
- Signature: (*itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.getShopURL

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.getStorageItemDescr

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.getStorageItemIcon

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.getStorageItemName

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.getStorageShellsData

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.showSellDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.showShop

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

- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.CONTEXT_MENU_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache._buildLocalCachePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache._getCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache._onRead (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache._setCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache.read (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache.write (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec.count (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec.intCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec.typeIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getArtefactIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getBoosterIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getModuleIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getShellIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getStyleIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.hasShellIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.hasStyleIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.hasVehicleIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.STORE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.as_initS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.navigateToStore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.selectAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.sellAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._StorageCategoryForSellView__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._StorageCategoryForSellView__onSellModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._StorageCategoryForSellView__updateUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._buildItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._createDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getItemSortKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getRequestCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getVoList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.navigateToStore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.selectAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.sellAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView — INHERITS → gui.Scaleform.daapi.view.meta.StorageCategoryForSellViewMeta.StorageCategoryForSellViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._SelectableDataProvider__createVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._SelectableDataProvider__getOriginalItemPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._SelectableDataProvider__updateSelectedSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._createCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._refreshItemsByIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._refreshSingleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.getSelectedItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.getTotalPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.isAllSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.selectAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.toggleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider — INHERITS → gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache._getCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache._setCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache.set (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache — INHERITS → helpers.local_cache.FileLocalCache (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:51Z | runtime_introspection | Read-only REPL inventory: 145 symbols and 134 relationships.
