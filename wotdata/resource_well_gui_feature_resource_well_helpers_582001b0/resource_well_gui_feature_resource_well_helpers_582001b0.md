# resource_well.gui.feature.resource_well_helpers runtime API

- Module: resource_well.gui.feature.resource_well_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:36Z
- Symbols: 181
- Resources: 0

## Runtime symbols

### resource_well.gui.feature.resource_well_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "AccountSettings", 
    "CHANNEL_NAME_PREFIX", 
    "EventMode", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "IResourceWellController", 
    "PurchaseMode", 
    "RESOURCE_WELL_FORBIDDEN_TOKEN", 
    "ResourceWell", 
    "VehicleCounterModel", 
    "_PurchaseModeToEventModeMap", 
    "_logger", 
    "absolute_import", 
    "convertPurchaseToEventMode", 
    "dependency", 
    "fillVehicleCounter", 
    "findFirst", 
    "getForbiddenAccountToken", 
    "getNextSerialRewardID", 
    "getNotificationSettings", 
    "getNumberChannelName", 
    "getRewardStyle", 
    "getRewardVehiclesInInventory", 
    "getSerialNumber", 
    "getSettings", 
    "hasRequiredStyle", 
    "isBannerSettingSet", 
    "isEventEndingsSoon", 
    "isFinishNotificationShown", 
    "isNotificationShown", 
    "isStartNotificationShown", 
    "iteritems", 
    "logging", 
    "setBannerSettings", 
    "setFinishNotificationShown", 
    "setIsNotificationShown", 
    "setStartNotificationShown", 
    "time_utils", 
    "typing"
  ]
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings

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

### resource_well.gui.feature.resource_well_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.AccountSettings"
}

### resource_well.gui.feature.resource_well_helpers.CHANNEL_NAME_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### resource_well.gui.feature.resource_well_helpers.EventMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ONE_SERIAL_PRODUCT", 
    "SEQUENTIAL_PRODUCT", 
    "TWO_PARALLEL_PRODUCTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### resource_well.gui.feature.resource_well_helpers.GUI_ITEM_TYPE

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

### resource_well.gui.feature.resource_well_helpers.ICustomizationService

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

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.ICustomizationService"
}

### resource_well.gui.feature.resource_well_helpers.IItemsCache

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

### resource_well.gui.feature.resource_well_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IItemsCache"
}

### resource_well.gui.feature.resource_well_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IItemsCache"
}

### resource_well.gui.feature.resource_well_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IItemsCache"
}

### resource_well.gui.feature.resource_well_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IItemsCache"
}

### resource_well.gui.feature.resource_well_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IItemsCache"
}

### resource_well.gui.feature.resource_well_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IItemsCache"
}

### resource_well.gui.feature.resource_well_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IItemsCache"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "config", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onEventUpdated", 
    "onNumberRequesterUpdated", 
    "onSettingsChanged", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.IResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.IResourceWellController"
}

### resource_well.gui.feature.resource_well_helpers.PurchaseMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ONE_SERIAL_PRODUCT", 
    "SEQUENTIAL_PRODUCT", 
    "TWO_PARALLEL_PRODUCTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### resource_well.gui.feature.resource_well_helpers.RESOURCE_WELL_FORBIDDEN_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### resource_well.gui.feature.resource_well_helpers.ResourceWell

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "END_SHOWN", 
    "FIRST_BANNER_ENTERING_MADE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "NOTIFICATIONS", 
    "SETTINGS", 
    "START_SHOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.feature.resource_well_helpers.VehicleCounterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsSerial", 
    "getIsVehicleCountAvailable", 
    "getVehicleCount", 
    "setIsSerial", 
    "setIsVehicleCountAvailable", 
    "setVehicleCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### resource_well.gui.feature.resource_well_helpers.VehicleCounterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.VehicleCounterModel"
}

### resource_well.gui.feature.resource_well_helpers.VehicleCounterModel.getIsSerial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.VehicleCounterModel"
}

### resource_well.gui.feature.resource_well_helpers.VehicleCounterModel.getIsVehicleCountAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.VehicleCounterModel"
}

### resource_well.gui.feature.resource_well_helpers.VehicleCounterModel.getVehicleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.VehicleCounterModel"
}

### resource_well.gui.feature.resource_well_helpers.VehicleCounterModel.setIsSerial

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.VehicleCounterModel"
}

### resource_well.gui.feature.resource_well_helpers.VehicleCounterModel.setIsVehicleCountAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.VehicleCounterModel"
}

### resource_well.gui.feature.resource_well_helpers.VehicleCounterModel.setVehicleCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource_well_helpers.VehicleCounterModel"
}

### resource_well.gui.feature.resource_well_helpers._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### resource_well.gui.feature.resource_well_helpers.convertPurchaseToEventMode

- Kind: function
- Signature: (mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.fillVehicleCounter

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.getForbiddenAccountToken

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.getNextSerialRewardID

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.getNotificationSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.getNumberChannelName

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.getRewardStyle

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.getRewardVehiclesInInventory

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.getSerialNumber

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.getSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.hasRequiredStyle

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.isBannerSettingSet

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.isEventEndingsSoon

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.isFinishNotificationShown

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.isNotificationShown

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.isStartNotificationShown

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.setBannerSettings

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.setFinishNotificationShown

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.setIsNotificationShown

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource_well_helpers.setStartNotificationShown

- Kind: function
- Signature: ()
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

- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings._getValue (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings._readSection (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings._setValue (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.clearCache (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.convert (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getCounters (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getFilter (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getManualData (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getSettings (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.setCounters (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.setFilter (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.setManualData (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.setSettings (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.resource_well_helpers.EventMode — INHERITS → enum.Enum (Runtime class __bases__)
- resource_well.gui.feature.resource_well_helpers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.buyItems (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.closeCustomization (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.createCtx (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.destroyCtx (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.fini (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getCamouflages (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getCtx (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getHightlighter (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getItemByCD (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getItemByID (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getItems (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getPaints (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getStyles (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.highlightRegions (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.init (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.selectRegions (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.sellItem (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.setDOFparams (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.showCustomization (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.startHighlighter (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_PROPERTY → resource_well.gui.feature.resource_well_helpers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — DECLARES_PROPERTY → resource_well.gui.feature.resource_well_helpers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- resource_well.gui.feature.resource_well_helpers.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.resource_well_helpers.IItemsCache — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IItemsCache.fini (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IItemsCache — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IItemsCache.init (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IItemsCache — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IItemsCache — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IItemsCache.update (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IItemsCache — DECLARES_PROPERTY → resource_well.gui.feature.resource_well_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- resource_well.gui.feature.resource_well_helpers.IItemsCache — DECLARES_PROPERTY → resource_well.gui.feature.resource_well_helpers.IItemsCache.items (Runtime property descriptor)
- resource_well.gui.feature.resource_well_helpers.IItemsCache — DECLARES_PROPERTY → resource_well.gui.feature.resource_well_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- resource_well.gui.feature.resource_well_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — DECLARES_PROPERTY → resource_well.gui.feature.resource_well_helpers.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.feature.resource_well_helpers.IResourceWellController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.feature.resource_well_helpers.PurchaseMode — INHERITS → enum.Enum (Runtime class __bases__)
- resource_well.gui.feature.resource_well_helpers.ResourceWell — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.resource_well_helpers.VehicleCounterModel — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.VehicleCounterModel._initialize (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.VehicleCounterModel — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.VehicleCounterModel.getIsSerial (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.VehicleCounterModel — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.VehicleCounterModel.getIsVehicleCountAvailable (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.VehicleCounterModel — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.VehicleCounterModel.getVehicleCount (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.VehicleCounterModel — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.VehicleCounterModel.setIsSerial (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.VehicleCounterModel — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.VehicleCounterModel.setIsVehicleCountAvailable (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.VehicleCounterModel — DECLARES_METHOD → resource_well.gui.feature.resource_well_helpers.VehicleCounterModel.setVehicleCount (Runtime class dictionary)
- resource_well.gui.feature.resource_well_helpers.VehicleCounterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- resource_well.gui.feature.resource_well_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- resource_well.gui.feature.resource_well_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- resource_well.gui.feature.resource_well_helpers — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- resource_well.gui.feature.resource_well_helpers — IMPORTS → logging (Runtime module namespace reference)
- resource_well.gui.feature.resource_well_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:36Z | runtime_introspection | Read-only REPL inventory: 181 symbols and 160 relationships.
