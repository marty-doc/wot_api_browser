# gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:29Z
- Symbols: 342
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "ACTION_TOOLTIPS_TYPE", 
    "AccountSettings", 
    "CACHE_SYNC_REASON", 
    "CURRENCIES_CONSTANTS", 
    "Currency", 
    "CustomizationType", 
    "FITTING_TYPES", 
    "GOODIE_VARIETY", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IRestoreController", 
    "ITEM_TYPES", 
    "IWotPlusController", 
    "ItemTags", 
    "MONEY_UNDEFINED", 
    "R", 
    "REQ_CRITERIA", 
    "SeasonType", 
    "SystemMessages", 
    "TYPES_ORDER", 
    "TankSetupGroupsId", 
    "VehicleSellDialog", 
    "VehicleSellDialogMeta", 
    "VehicleSeller", 
    "_BARRACKS_DROP_DOWN_DATA_PROVIDER", 
    "_BoosterData", 
    "_CustomizationData", 
    "_DEMOUNT_KIT_ONE", 
    "_DK_CURRENCY", 
    "_INVENTORY_SHELLS", 
    "_ModulesData", 
    "_OptionalDeviceData", 
    "_SETTINGS_KEY", 
    "_SETTINGS_OPEN_ENTRY", 
    "_ShellData", 
    "_VSDItemData", 
    "_VSDMoney", 
    "_WOT_PLUS_ONE", 
    "_WP_CURRENCY", 
    "_findCurrency", 
    "_getCurrencyIterator", 
    "_getDialogSettings", 
    "_getSlidingComponentOpened", 
    "_setSlidingComponentOpened", 
    "absolute_import", 
    "backport", 
    "decorators", 
    "dependency", 
    "event_dispatcher", 
    "formatDeletedTankmanStr", 
    "g_clientUpdateManager", 
    "getCustomizationItemSellCountForVehicle", 
    "getDemountKitForOptDevice", 
    "getRoleTextWithLabel", 
    "int2roman", 
    "isDemountKitApplicableTo", 
    "iterVehTypeCDsInNationGroup", 
    "makeHtmlString", 
    "makeTooltip", 
    "packActionTooltipData", 
    "packItemActionTooltipData", 
    "plugins", 
    "showBuyGoldForEquipment", 
    "text_styles", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ACTION_TOOLTIPS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AMMO", 
    "BOOSTER", 
    "CAMOUFLAGE", 
    "ECONOMICS", 
    "EMBLEMS", 
    "ITEM", 
    "RENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.CURRENCIES_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BPBIT", 
    "BPCOIN", 
    "BPCOIN_COLOR", 
    "BPCOIN_INDEX", 
    "BRCOIN", 
    "CREDITS", 
    "CREDITS_COLOR", 
    "CREDITS_INDEX", 
    "CRYSTAL", 
    "CRYSTAL_COLOR", 
    "CRYSTAL_INDEX", 
    "EQUIP_COIN", 
    "EQUIP_COIN_COLOR", 
    "EQUIP_COIN_INDEX", 
    "ERROR", 
    "EVENT_COIN", 
    "EVENT_COIN_COLOR", 
    "EVENT_COIN_INDEX", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG_COLOR", 
    "GOLD_COLOR", 
    "GOLD_INDEX", 
    "SINGAPORE_ALTERNATIVE_CURRENCIES_SET", 
    "WDR_COIN", 
    "WDR_COIN_COLOR", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.CustomizationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.FITTING_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ARTEFACT_SLOTS", 
    "BATTLE_ABILITY", 
    "BOOSTER", 
    "CHASSIS_FITTING_ITEM_RENDERER", 
    "CREW_BOOKS", 
    "CUSTOMIZATION", 
    "ENGINE_FITTING_BIG_ITEM_RENDERER", 
    "ENGINE_FITTING_ITEM_RENDERER", 
    "EQUIPMENT", 
    "FITTING_RENDERERS", 
    "GUN_TURRET_FITTING_ITEM_RENDERER", 
    "HANGAR_POPOVER_TOP_MARGIN", 
    "ITEM_TARGETS", 
    "LARGE_POPOVER_WIDTH", 
    "MANDATORY_SLOTS", 
    "MANDATORY_SLOTS_OVERRIDES", 
    "MEDUIM_POPOVER_WIDTH", 
    "MODULE", 
    "MODULE_FITTING_RENDERER_DATA_CLASS_NAME", 
    "OPTIONAL_DEVICE", 
    "ORDER", 
    "RADIO_FITTING_ITEM_RENDERER", 
    "RESERVES_SLOTS", 
    "RESERVE_FITTING_ITEM_RENDERER", 
    "RESERVE_PARAMS_ITEM_RENDERER", 
    "RESERVE_POPOVER_WIDTH", 
    "RESERVE_SLOT1", 
    "RESERVE_SLOT2", 
    "RESERVE_SLOT3", 
    "SHELL", 
    "SHORT_POPOVER_WIDTH", 
    "STORE_SLOTS", 
    "TARGET_HANGAR", 
    "TARGET_HANGAR_CANT_INSTALL", 
    "TARGET_HANGAR_DUPLICATE", 
    "TARGET_OTHER", 
    "TARGET_VEHICLE", 
    "VEHICLE", 
    "VEHICLE_CHASSIS", 
    "VEHICLE_CHASSIS_OVERRIDE", 
    "VEHICLE_DUAL_GUN", 
    "VEHICLE_ENGINE", 
    "VEHICLE_GUN", 
    "VEHICLE_GUN_OVERRIDE", 
    "VEHICLE_RADIO", 
    "VEHICLE_TURRET", 
    "VEHICLE_WHEELED_CHASSIS", 
    "VEHPREVIEW_POPOVER_MIN_AVAILABLE_HEIGHT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.GOODIE_VARIETY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BOOSTER", 
    "BOOSTER_NAME", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KIT_NAME", 
    "DISCOUNT", 
    "DISCOUNT_LIKE", 
    "DISCOUNT_NAME", 
    "MENTORING_LICENSE", 
    "MENTORING_LICENSE_NAME", 
    "NAME_TO_ID", 
    "RECERTIFICATION_FORM", 
    "RECERTIFICATION_FORM_NAME"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController.getDismissedTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController.getMaxTankmenBufferLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController.getTankmenBeingDeleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController.getTankmenDeletedBySelling

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ItemTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ADD_NATIONAL_EMBLEM", 
    "BATTLE_EFFECT", 
    "DIM", 
    "DISABLE_VERTICAL_MIRROR", 
    "FULL_RGB", 
    "HIDDEN_IN_UI", 
    "HIDE_IF_INCOMPATIBLE", 
    "IGR", 
    "IS_3D", 
    "LOCKED_ON_VEHICLE", 
    "NATIONAL_EMBLEM", 
    "ONLY_VERTICAL_MIRROR", 
    "PREMIUM_IGR", 
    "PROGRESSION_REQUIRED", 
    "PROGRESSION_REWIND_ENABLED", 
    "QUESTS_PROGRESSION", 
    "RARE", 
    "SHOW_DISABLED", 
    "STYLE_ONLY", 
    "STYLE_PROGRESSION", 
    "STYLE_SERIAL_NUMBER", 
    "VEHICLE_BOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.SeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.SeasonType"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.TankSetupGroupsId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "OPTIONAL_DEVICES_AND_BOOSTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "_VehicleSellDialog__accountMoney", 
    "_VehicleSellDialog__addVSDItem", 
    "_VehicleSellDialog__c11nService", 
    "_VehicleSellDialog__controlNumber", 
    "_VehicleSellDialog__doSellVehicle", 
    "_VehicleSellDialog__enteredControlNumber", 
    "_VehicleSellDialog__getControlQuestion", 
    "_VehicleSellDialog__getCrewData", 
    "_VehicleSellDialog__getIsDemountKitEnabled", 
    "_VehicleSellDialog__getNationGroupVehicles", 
    "_VehicleSellDialog__getOtherVehiclesShells", 
    "_VehicleSellDialog__getSellVehicleData", 
    "_VehicleSellDialog__goodiesCache", 
    "_VehicleSellDialog__income", 
    "_VehicleSellDialog__isCrewDismissal", 
    "_VehicleSellDialog__isDemountKitEnabled", 
    "_VehicleSellDialog__items", 
    "_VehicleSellDialog__itemsCache", 
    "_VehicleSellDialog__nationGroupVehicles", 
    "_VehicleSellDialog__onSellLimitUpdate", 
    "_VehicleSellDialog__onSetCrystalHandler", 
    "_VehicleSellDialog__onSetEquipCoinHandler", 
    "_VehicleSellDialog__onSetGoldHandler", 
    "_VehicleSellDialog__onSetGoodiesHandler", 
    "_VehicleSellDialog__otherVehicleShells", 
    "_VehicleSellDialog__prepareInventoryModules", 
    "_VehicleSellDialog__prepareInventoryShells", 
    "_VehicleSellDialog__prepareOnVehicleShells", 
    "_VehicleSellDialog__prepareVehicleBoosters", 
    "_VehicleSellDialog__prepareVehicleCustomizations", 
    "_VehicleSellDialog__prepareVehicleEquipments", 
    "_VehicleSellDialog__prepareVehicleOptionalDevices", 
    "_VehicleSellDialog__restore", 
    "_VehicleSellDialog__sendControlQuestion", 
    "_VehicleSellDialog__shopResyncHandler", 
    "_VehicleSellDialog__subscribe", 
    "_VehicleSellDialog__unsubscribe", 
    "_VehicleSellDialog__updateMoney", 
    "_VehicleSellDialog__updateSubmitButton", 
    "_VehicleSellDialog__updateTotalCost", 
    "_VehicleSellDialog__useCtrlQuestion", 
    "_VehicleSellDialog__vehInvID", 
    "_VehicleSellDialog__vehicle", 
    "_VehicleSellDialog__vehicleSellPrice", 
    "_VehicleSellDialog__wotPlus", 
    "_dispose", 
    "_populate", 
    "onSelectionChanged", 
    "onWindowClose", 
    "sell", 
    "setCrewDismissal", 
    "setDialogSettings", 
    "setUserInput"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__addVSDItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__doSellVehicle

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getControlQuestion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getCrewData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getIsDemountKitEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getNationGroupVehicles

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getOtherVehiclesShells

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getSellVehicleData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSellLimitUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSetCrystalHandler

- Kind: method
- Signature: (self, crystals)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSetEquipCoinHandler

- Kind: method
- Signature: (self, equipCoin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSetGoldHandler

- Kind: method
- Signature: (self, gold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSetGoodiesHandler

- Kind: method
- Signature: (self, goodies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareInventoryModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareInventoryShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareOnVehicleShells

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareVehicleBoosters

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareVehicleCustomizations

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareVehicleEquipments

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareVehicleOptionalDevices

- Kind: method
- Signature: (self, vehicle, currentBalance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__sendControlQuestion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__shopResyncHandler

- Kind: method
- Signature: (self, reason, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__updateMoney

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__updateSubmitButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__updateTotalCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__useCtrlQuestion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.onSelectionChanged

- Kind: method
- Signature: (self, itemID, toInventory, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.sell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.setCrewDismissal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.setDialogSettings

- Kind: method
- Signature: (self, isOpen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.setUserInput

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "as_enableButtonS", 
    "as_setControlQuestionDataS", 
    "as_setDataS", 
    "as_setSellEnabledS", 
    "as_setTotalS", 
    "as_updateAccountMoneyS", 
    "as_visibleControlBlockS", 
    "onSelectionChanged", 
    "sell", 
    "setCrewDismissal", 
    "setDialogSettings", 
    "setUserInput"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_enableButtonS

- Kind: method
- Signature: (self, value, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_setControlQuestionDataS

- Kind: method
- Signature: (self, isGold, value, question)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_setSellEnabledS

- Kind: method
- Signature: (self, value, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_setTotalS

- Kind: method
- Signature: (self, common, total)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_updateAccountMoneyS

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_visibleControlBlockS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.onSelectionChanged

- Kind: method
- Signature: (self, itemID, toInventory, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.sell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.setCrewDismissal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.setDialogSettings

- Kind: method
- Signature: (self, isOpen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.setUserInput

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_VehicleSeller__accumulatePrice", 
    "_VehicleSeller__formatPrice", 
    "_VehicleSeller__getGainSpendMoney", 
    "_VehicleSeller__hasPairModification", 
    "_VehicleSeller__lobbyContext", 
    "_VehicleSeller__restore", 
    "_VehicleSeller__splitDataByVehicle", 
    "_VehicleSeller__splitInventory", 
    "_errorHandler", 
    "_request", 
    "_successHandler", 
    "boosters", 
    "customizationItems", 
    "eqs", 
    "gainMoney", 
    "getCurrencyString", 
    "inventory", 
    "isCrewDismiss", 
    "isDismantlingForMoney", 
    "isRemovedAfterRent", 
    "itemsForDemountKit", 
    "itemsFreeToDemount", 
    "nationGroupVehs", 
    "optDevs", 
    "shells", 
    "spendMoney", 
    "usedDemountKitsCount", 
    "vehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__accumulatePrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__formatPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__getGainSpendMoney

- Kind: method
- Signature: (self, currentVehicle, vehicles, vehShells, vehEqs, boosters, optDevicesToSell, inventory, customizationItems, itemsForDemountKit, itemsForFreeDemount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__splitDataByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__splitInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller.getCurrencyString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._BoosterData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._CustomizationData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._DEMOUNT_KIT_ONE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._DK_CURRENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._INVENTORY_SHELLS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._ModulesData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._OptionalDeviceData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_OptionalDeviceData__getAlertIconTooltip", 
    "_OptionalDeviceData__itemsCache", 
    "_OptionalDeviceData__lobbyContext", 
    "_OptionalDeviceData__wotPlus"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._OptionalDeviceData._OptionalDeviceData__getAlertIconTooltip

- Kind: method
- Signature: (cls, optDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._OptionalDeviceData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._SETTINGS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._SETTINGS_OPEN_ENTRY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._ShellData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_VSDItemData__fittingItem", 
    "_VSDItemData__itemType", 
    "_flashData", 
    "_itemRemovalPrice", 
    "_itemSellPrice", 
    "guiItem", 
    "isRemovableForMoney", 
    "itemRemovalPrice", 
    "itemSellPrice", 
    "itemType", 
    "removeCurrency", 
    "setItemID", 
    "toFlashVO", 
    "toInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.guiItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.isRemovableForMoney

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.itemRemovalPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.itemSellPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.itemType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.removeCurrency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.setItemID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.toFlashVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.toInventory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "extract", 
    "getShortage", 
    "isEmpty", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney.extract

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney.getShortage

- Kind: method
- Signature: (self, have)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._WOT_PLUS_ONE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._WP_CURRENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._findCurrency

- Kind: function
- Signature: (have, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._getCurrencyIterator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._getDialogSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._getSlidingComponentOpened

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._setSlidingComponentOpened

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.formatDeletedTankmanStr

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.g_clientUpdateManager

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.getCustomizationItemSellCountForVehicle

- Kind: function
- Signature: (item, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.getDemountKitForOptDevice

- Kind: function
- Signature: (optDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.getRoleTextWithLabel

- Kind: function
- Signature: (role, roleLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.isDemountKitApplicableTo

- Kind: function
- Signature: (optDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.iterVehTypeCDsInNationGroup

- Kind: function
- Signature: (requestVehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.packActionTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.packItemActionTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.showBuyGoldForEquipment

- Kind: function
- Signature: (fullPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.viewvalues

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

- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ACTION_TOOLTIPS_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.CURRENCIES_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.FITTING_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getTier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ItemTags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.SeasonType — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.TankSetupGroupsId — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_enableButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_setControlQuestionDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_setSellEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_setTotalS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_updateAccountMoneyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_visibleControlBlockS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.onSelectionChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.setCrewDismissal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.setDialogSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.setUserInput (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__addVSDItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__doSellVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getControlQuestion (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getCrewData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getIsDemountKitEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getNationGroupVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getOtherVehiclesShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getSellVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSellLimitUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSetCrystalHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSetEquipCoinHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSetGoldHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSetGoodiesHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareInventoryModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareInventoryShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareOnVehicleShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareVehicleBoosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareVehicleCustomizations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareVehicleEquipments (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareVehicleOptionalDevices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__sendControlQuestion (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__shopResyncHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__subscribe (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__unsubscribe (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__updateMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__updateSubmitButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__updateTotalCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.onSelectionChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.setCrewDismissal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.setDialogSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.setUserInput (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__useCtrlQuestion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog — INHERITS → gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__accumulatePrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__formatPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__getGainSpendMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__splitDataByVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__splitInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller.getCurrencyString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller — INHERITS → gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._BoosterData — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._CustomizationData — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._ModulesData — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._OptionalDeviceData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._OptionalDeviceData._OptionalDeviceData__getAlertIconTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._OptionalDeviceData — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._ShellData — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.setItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.toFlashVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.guiItem (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.isRemovableForMoney (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.itemRemovalPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.itemSellPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.itemType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.removeCurrency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.toInventory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney.extract (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney.isEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:29Z | runtime_introspection | Read-only REPL inventory: 342 symbols and 324 relationships.
