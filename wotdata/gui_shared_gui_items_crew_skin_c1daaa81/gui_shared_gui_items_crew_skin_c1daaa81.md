# gui.shared.gui_items.crew_skin runtime API

- Module: gui.shared.gui_items.crew_skin
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:04Z
- Symbols: 167
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.crew_skin

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "AccountSettings", 
    "CREW_SKINS_VIEWED", 
    "CREW_SKIN_RARITY", 
    "CrewSkin", 
    "FittingItem", 
    "GUI_ITEM_TYPE", 
    "GenderRestrictionsLocales", 
    "NO_CREW_SKIN_ID", 
    "Rarity", 
    "SkinInvData", 
    "TANKMAN_SEX", 
    "absolute_import", 
    "i18n", 
    "localizedFullName", 
    "parseIntCompactDescr", 
    "tankmen", 
    "viewitems"
  ]
}

### gui.shared.gui_items.crew_skin.AccountSettings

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

### gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.AccountSettings"
}

### gui.shared.gui_items.crew_skin.CREW_SKINS_VIEWED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.crew_skin.CREW_SKIN_RARITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "EPIC", 
    "RARE"
  ], 
  "bases": []
}

### gui.shared.gui_items.crew_skin.CrewSkin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_CrewSkin__freeCount", 
    "_CrewSkin__id", 
    "_CrewSkin__tankmenIDs", 
    "_crewSkinsConfig", 
    "_getDescriptor", 
    "_skinData", 
    "getDescription", 
    "getFirstName", 
    "getFreeCount", 
    "getHistorical", 
    "getID", 
    "getIconID", 
    "getIconName", 
    "getLastName", 
    "getLocalizedFullName", 
    "getNation", 
    "getNewCount", 
    "getRarity", 
    "getSex", 
    "getSoundSetID", 
    "getTankmenIDs", 
    "getTotalCount", 
    "inAccount", 
    "isNew"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.shared.gui_items.crew_skin.CrewSkin._crewSkinsConfig

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin._skinData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.getFirstName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.getFreeCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.getHistorical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.getIconID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.getLastName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.getLocalizedFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.getNewCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.getRarity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.getSex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.getSoundSetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.getTankmenIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.getTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.inAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.CrewSkin.isNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.CrewSkin"
}

### gui.shared.gui_items.crew_skin.FittingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 97, 
  "attribute_names": [
    "TARGETS", 
    "_MECHANICS_FACTORY", 
    "_buyPrices", 
    "_compare", 
    "_descriptor", 
    "_fullyConfigured", 
    "_getAltPrice", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_getShortInfoKey", 
    "_inventoryCount", 
    "_isBoughtForAltPrice", 
    "_isEnoughMoney", 
    "_isHidden", 
    "_isInitiallyUnlocked", 
    "_isUnlocked", 
    "_mayConsumeWalletResources", 
    "_mayPurchase", 
    "_rentInfo", 
    "_restoreInfo", 
    "_sellPrices", 
    "_sortByType", 
    "buyPrices", 
    "descriptor", 
    "fullDescription", 
    "fullyConfigured", 
    "getBigHighlightType", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBuyPrice", 
    "getConflictedEquipments", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getMechanics", 
    "getOverlayType", 
    "getParams", 
    "getRentPackage", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortInfo", 
    "getTarget", 
    "icon", 
    "iconSmall", 
    "inventoryCount", 
    "isBoughtForAltPrice", 
    "isCollectible", 
    "isForSale", 
    "isHidden", 
    "isInInventory", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInitiallyUnlocked", 
    "isInstalled", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isRemovable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isSecret", 
    "isUnlocked", 
    "level", 
    "longDescriptionSpecial", 
    "longUserName", 
    "mayInstall", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "mayRemove", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentPrice", 
    "name", 
    "rentInfo", 
    "rentLeftTime", 
    "restoreInfo", 
    "sellPrices", 
    "shortDescription", 
    "shortDescriptionSpecial", 
    "shortUserName", 
    "userName", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.crew_skin.FittingItem._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem._getShortInfoKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem._isEnoughMoney

- Kind: method
- Signature: (cls, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.fullyConfigured

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getBigHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getBigOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getConflictedEquipments

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getShopIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.getTarget

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isBoughtForAltPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isInInventory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isInitiallyUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isRemovable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.isUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.mayObtainForMoney

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.mayObtainWithMoneyExchange

- Kind: method
- Signature: (self, money, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.mayPurchaseWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.mayRemove

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.rentInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.restoreInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.sellPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.FittingItem.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_skin.FittingItem"
}

### gui.shared.gui_items.crew_skin.GUI_ITEM_TYPE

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

### gui.shared.gui_items.crew_skin.GenderRestrictionsLocales

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "KEYS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.crew_skin.NO_CREW_SKIN_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.crew_skin.Rarity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STRINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.crew_skin.SkinInvData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ITEMS", 
    "OUTFITS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.crew_skin.TANKMAN_SEX

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "AVAILABLE", 
    "FEMALE", 
    "MALE", 
    "NONE", 
    "getTankmanSex"
  ], 
  "bases": []
}

### gui.shared.gui_items.crew_skin.TANKMAN_SEX.getTankmanSex

- Kind: method
- Signature: (tmanDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.crew_skin.TANKMAN_SEX"
}

### gui.shared.gui_items.crew_skin.localizedFullName

- Kind: function
- Signature: (crewSkin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.crew_skin.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.crew_skin.viewitems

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

- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.convert (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.crew_skin.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin._crewSkinsConfig (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin._skinData (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.getDescription (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.getFirstName (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.getFreeCount (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.getHistorical (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.getID (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.getIconID (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.getIconName (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.getLastName (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.getLocalizedFullName (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.getNation (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.getNewCount (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.getRarity (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.getSex (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.getSoundSetID (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.getTankmenIDs (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.getTotalCount (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.inAccount (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.crew_skin.CrewSkin.isNew (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.CrewSkin — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem._compare (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem._isEnoughMoney (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem._sortByType (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getBigHighlightType (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getBuyPrice (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getParams (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getSellPrice (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.getTarget (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.mayRent (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_METHOD → gui.shared.gui_items.crew_skin.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.descriptor (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.fullyConfigured (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.icon (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.isForSale (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.isInInventory (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.isPremium (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.isRemovable (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.isRentable (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.isRented (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.isSecret (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.isUnlocked (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.level (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.longUserName (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.name (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.rentInfo (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.restoreInfo (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.sellPrices (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.userName (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.crew_skin.FittingItem.userType (Runtime property descriptor)
- gui.shared.gui_items.crew_skin.FittingItem — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.crew_skin.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.crew_skin.GenderRestrictionsLocales — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.crew_skin.Rarity — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.crew_skin.SkinInvData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.crew_skin.TANKMAN_SEX — DECLARES_METHOD → gui.shared.gui_items.crew_skin.TANKMAN_SEX.getTankmanSex (Runtime class dictionary)
- gui.shared.gui_items.crew_skin — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.crew_skin — IMPORTS → items.tankmen (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:04Z | runtime_introspection | Read-only REPL inventory: 167 symbols and 161 relationships.
