# gui.Scaleform.daapi.view.common.filter_popover runtime API

- Module: gui.Scaleform.daapi.view.common.filter_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:33Z
- Symbols: 374
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.common.filter_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "AccountSettings", 
    "BattlePassCarouselFilterPopover", 
    "BattlePassFilterConsts", 
    "CustomizationButtons", 
    "CustomizationHangarVehicleFilterLogger", 
    "CustomizationViewKeys", 
    "FILTER_KEYS", 
    "FILTER_POPOVER_SECTION", 
    "FilterSetupContext", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS", 
    "HangarTankCarouselFilterPopover", 
    "IBattlePassController", 
    "IHangarGuiController", 
    "IItemsCache", 
    "ISettingsCore", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "SETTINGS_SECTIONS", 
    "StorageBlueprintsFilterPopover", 
    "TANK_CAROUSEL_FILTER", 
    "TankCarouselFilterPopover", 
    "TankCarouselFilterPopoverMeta", 
    "VEHICLE_CAROUSEL_COUNTERS_SEEN", 
    "VEHICLE_CLASS_NAME", 
    "VEHICLE_LEVELS", 
    "VEHICLE_ROLES_LABELS", 
    "VEHICLE_ROLES_LABELS_BY_CLASS", 
    "VEHICLE_TYPES_ORDER", 
    "VehiclesFilterPopover", 
    "_CAPS", 
    "_VEHICLE_LEVEL_FILTERS", 
    "_logger", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "constants", 
    "dependency", 
    "getButtonsAssetPath", 
    "getCustomizationTypeAssetPath", 
    "getFilterPopoverSetupContexts", 
    "getLevelsAssetPath", 
    "getNationsFilterAssetPath", 
    "getVehicleTypeAssetPath", 
    "isVehicleFilterNew", 
    "itertools", 
    "level", 
    "logging", 
    "makeTooltip", 
    "settings_constants", 
    "text_styles", 
    "toRomanRangeString", 
    "typing", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings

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

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.BattlePassCarouselFilterPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattlePassCarouselFilterPopover__battlePassController", 
    "_generateMapping", 
    "_getInitialVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.BattlePassCarouselFilterPopover._generateMapping

- Kind: method
- Signature: (cls, hasRented, hasEvent, hasRoles, hasCustomization, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.BattlePassCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.BattlePassCarouselFilterPopover._getInitialVO

- Kind: method
- Signature: (self, filters, xpRateMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.BattlePassCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.BattlePassFilterConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FILTERS_KEYS", 
    "FILTER_KEY_COMMON", 
    "FILTER_KEY_SEASON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.CustomizationButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "EXTERIOR", 
    "TO_EXTERIOR", 
    "TO_GARAGE", 
    "TO_THE_VIDEO", 
    "VEHICLES_LIST", 
    "VEHICLE_FILTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.CustomizationHangarVehicleFilterLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onFilterButtonClick"
  ], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger", 
    "uilogging.customization_3d_objects.logger._TutorialMixin"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.CustomizationHangarVehicleFilterLogger.onFilterButtonClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.CustomizationHangarVehicleFilterLogger"
}

### gui.Scaleform.daapi.view.common.filter_popover.CustomizationViewKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ATTACHMENTS_VIDEO", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_HANGAR_3D_SCENE", 
    "CUSTOMIZATION_RARITY_REWARD_VIEW", 
    "EXTERIOR", 
    "HANGAR", 
    "VEHICLES_LIST", 
    "VEHICLE_CAROUSEL", 
    "VEHICLE_FILTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.FILTER_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BONUS", 
    "CAN_INSTALL_ATTACHMENTS", 
    "CLAN_RENTED", 
    "CRYSTALS", 
    "ELITE", 
    "EVENT", 
    "FAVORITE", 
    "FREE_XP_RESERVE", 
    "IGR", 
    "OWN_3D_STYLE", 
    "PREMIUM", 
    "RANKED", 
    "RENTED", 
    "SEARCH_NAME_VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.FILTER_POPOVER_SECTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CUSTOMIZATION", 
    "HIDDEN", 
    "LEVELS", 
    "NATIONS", 
    "PROGRESSIONS", 
    "ROLES", 
    "ROLES_WITH_EXTRA", 
    "SPECIALS", 
    "TEXT_SEARCH", 
    "VEHICLE_TYPES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.FilterSetupContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_HangarTankCarouselFilterPopover__hangarGuiCtrl", 
    "_HangarTankCarouselFilterPopover__settingsCore", 
    "_getBaseSpecialsList", 
    "_getInitialVO", 
    "changeFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover._getBaseSpecialsList

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover._getInitialVO

- Kind: method
- Signature: (self, filters, xpRateMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover.changeFilter

- Kind: method
- Signature: (self, sectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IItemsCache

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

### gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.SETTINGS_SECTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 77, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENTS_STORAGE", 
    "AIM_1", 
    "AIM_2", 
    "AIM_3", 
    "AIM_4", 
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLE_BORDER_MAP", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_HUD", 
    "BATTLE_MATTERS_QUESTS", 
    "BATTLE_PASS_STORAGE", 
    "CAROUSEL_FILTER_1", 
    "CAROUSEL_FILTER_2", 
    "CAROUSEL_FILTER_3", 
    "CAROUSEL_FILTER_3_GROUP", 
    "COMP7_CAROUSEL_FILTER_1", 
    "COMP7_CAROUSEL_FILTER_2", 
    "COMP7_CAROUSEL_FILTER_3", 
    "COMP7_LIGHT_CAROUSEL_FILTER_1", 
    "COMP7_LIGHT_CAROUSEL_FILTER_2", 
    "COMP7_LIGHT_CAROUSEL_FILTER_3", 
    "CONTACTS", 
    "CONTOUR", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "DOG_TAGS", 
    "EPICBATTLE_CAROUSEL_FILTER_1", 
    "EPICBATTLE_CAROUSEL_FILTER_2", 
    "EPICBATTLE_CAROUSEL_FILTER_3", 
    "EULA_VERSION", 
    "FALLOUT", 
    "FEEDBACK", 
    "FUN_RANDOM_CAROUSEL_FILTER_1", 
    "FUN_RANDOM_CAROUSEL_FILTER_2", 
    "FUN_RANDOM_CAROUSEL_FILTER_3", 
    "GAME", 
    "GAMEPLAY", 
    "GAME_EXTENDED", 
    "GAME_EXTENDED_2", 
    "GRAPHICS", 
    "GUI_START_BEHAVIOR", 
    "HOLIDAY_OPS", 
    "LIMITED_UI_1", 
    "LIMITED_UI_2", 
    "LIMITED_UI_PERMANENT_1", 
    "LIMITED_UI_PERMANENT_2", 
    "MAPBOX_CAROUSEL_FILTER_1", 
    "MAPBOX_CAROUSEL_FILTER_2", 
    "MAPBOX_CAROUSEL_FILTER_3", 
    "MARKERS", 
    "MARKS_ON_GUN", 
    "ONCE_ONLY_HINTS", 
    "ONCE_ONLY_HINTS_2", 
    "ONCE_ONLY_HINTS_3", 
    "ONCE_ONLY_HINTS_GROUP", 
    "PERSONAL_MISSION_3", 
    "PERSONAL_MISSION_4", 
    "QUESTS_PROGRESS", 
    "RANKED_CAROUSEL_FILTER_1", 
    "RANKED_CAROUSEL_FILTER_2", 
    "RANKED_CAROUSEL_FILTER_3", 
    "REFERRAL_PROGRAM", 
    "ROYALE_CAROUSEL_FILTER_1", 
    "ROYALE_CAROUSEL_FILTER_2", 
    "SENIORITY_AWARDS_STORAGE", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SOUND", 
    "SPG_AIM", 
    "UI_STORAGE", 
    "UI_STORAGE_2", 
    "UI_STORAGE_GROUP", 
    "UNIT_FILTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_generateMapping", 
    "_getInitialVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover._generateMapping

- Kind: method
- Signature: (self, hasRented, hasEvent, hasRoles, hasCustomization, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover._getInitialVO

- Kind: method
- Signature: (self, filters, xpRateMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TANK_CAROUSEL_FILTER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 91, 
  "attribute_names": [
    "CHECKBOX_INVENTORY", 
    "INFOTIP_COUNTER", 
    "INFOTIP_EVENT", 
    "INFOTIP_HEADER_DESCRIPTION", 
    "INFOTIP_HEADER_TITLE", 
    "INFOTIP_LEVELS", 
    "INFOTIP_NATIONS", 
    "INFOTIP_ONLY", 
    "INFOTIP_ONLY_ELITE", 
    "INFOTIP_ONLY_FAVORITE", 
    "INFOTIP_ONLY_PREMIUM", 
    "INFOTIP_RENT", 
    "INFOTIP_SEARCHNAMEVEHICLE", 
    "INFOTIP_VEHICLETYPES", 
    "POPOVER_CHECKBOX_BATTLEROYALE", 
    "POPOVER_CHECKBOX_ELITE", 
    "POPOVER_CHECKBOX_EVENT", 
    "POPOVER_CHECKBOX_FAVORITE", 
    "POPOVER_CHECKBOX_PREMIUM", 
    "POPOVER_CHECKBOX_RENTED", 
    "POPOVER_CHECKBOX_UNLOCK_AVAILABLE", 
    "POPOVER_COUNTER", 
    "POPOVER_LABEL_CUSTOMIZATION", 
    "POPOVER_LABEL_HIDDEN", 
    "POPOVER_LABEL_LEVELS", 
    "POPOVER_LABEL_NATIONS", 
    "POPOVER_LABEL_PROGRESSIONS", 
    "POPOVER_LABEL_ROLES_AT_SPG", 
    "POPOVER_LABEL_ROLES_ENUM", 
    "POPOVER_LABEL_ROLES_HEAVYTANK", 
    "POPOVER_LABEL_ROLES_LIGHTTANK", 
    "POPOVER_LABEL_ROLES_MEDIUMTANK", 
    "POPOVER_LABEL_SEARCHNAMEVEHICLE", 
    "POPOVER_LABEL_SPECIALS", 
    "POPOVER_LABEL_VEHICLEROLE", 
    "POPOVER_LABEL_VEHICLETYPES", 
    "POPOVER_TITLE", 
    "TOOLTIP_BATTLEROYALE_BODY", 
    "TOOLTIP_BATTLEROYALE_HEADER", 
    "TOOLTIP_BONUS_BODY", 
    "TOOLTIP_BONUS_HEADER", 
    "TOOLTIP_BROKEN_BODY", 
    "TOOLTIP_BROKEN_HEADER", 
    "TOOLTIP_CLANRENTED_BODY", 
    "TOOLTIP_CLANRENTED_HEADER", 
    "TOOLTIP_CRYSTALS_BODY", 
    "TOOLTIP_CRYSTALS_HEADER", 
    "TOOLTIP_CUSTOMIZATION_CANINSTALLATTACHMENTS_BODY", 
    "TOOLTIP_CUSTOMIZATION_OWN3DSTYLE_BODY", 
    "TOOLTIP_ELITE_BODY", 
    "TOOLTIP_ELITE_HEADER", 
    "TOOLTIP_EVENT_BODY", 
    "TOOLTIP_EVENT_HEADER", 
    "TOOLTIP_FAVORITE_BODY", 
    "TOOLTIP_FAVORITE_HEADER", 
    "TOOLTIP_FREEXPRESERVE_BODY", 
    "TOOLTIP_FREEXPRESERVE_HEADER", 
    "TOOLTIP_GAMEMODE_BODY", 
    "TOOLTIP_GAMEMODE_HEADER", 
    "TOOLTIP_IGR_BODY", 
    "TOOLTIP_IGR_HEADER", 
    "TOOLTIP_INVENTORY", 
    "TOOLTIP_INVENTORY_BODY", 
    "TOOLTIP_INVENTORY_HEADER", 
    "TOOLTIP_ISCOMMONPROGRESSION_BODY", 
    "TOOLTIP_ISCOMMONPROGRESSION_HEADER", 
    "TOOLTIP_ISCOMPETITIVEPROGRESSION_BODY", 
    "TOOLTIP_ISCOMPETITIVEPROGRESSION_HEADER", 
    "TOOLTIP_NATIONS_BODY", 
    "TOOLTIP_PARAMS", 
    "TOOLTIP_PARAMS_BODY", 
    "TOOLTIP_PARAMS_HEADER", 
    "TOOLTIP_PREMIUM_BODY", 
    "TOOLTIP_PREMIUM_HEADER", 
    "TOOLTIP_RANKED_BODY", 
    "TOOLTIP_RANKED_HEADER", 
    "TOOLTIP_RENTED_BODY", 
    "TOOLTIP_RENTED_HEADER", 
    "TOOLTIP_ROLE_BODY", 
    "TOOLTIP_RTSBATTLES_BODY", 
    "TOOLTIP_RTSBATTLES_HEADER", 
    "TOOLTIP_SEARCHINPUT_BODY", 
    "TOOLTIP_SEARCHINPUT_HEADER", 
    "TOOLTIP_TOGGLESWITCHCAROUSEL_BODY", 
    "TOOLTIP_TOGGLESWITCHCAROUSEL_HEADER", 
    "TOOLTIP_VEHICLETYPES_BODY", 
    "getRolesLabel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.TANK_CAROUSEL_FILTER.getRolesLabel

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TANK_CAROUSEL_FILTER"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BASE_SPECIALS_LIST", 
    "_TankCarouselFilterPopover__settingsCore", 
    "_dispose", 
    "_generateMapping", 
    "_getBaseSpecialsList", 
    "_getInitialVO", 
    "_hasClanWarsVehicles", 
    "_readRowCount", 
    "_saveRowCount", 
    "_update", 
    "switchCarouselType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._generateMapping

- Kind: method
- Signature: (cls, hasRented, hasEvent, hasRoles, hasCustomization, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._getBaseSpecialsList

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._getInitialVO

- Kind: method
- Signature: (self, filters, xpRateMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._hasClanWarsVehicles

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._readRowCount

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._saveRowCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover.switchCarouselType

- Kind: method
- Signature: (self, selected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setInitDataS", 
    "as_setStateS", 
    "as_showCounterS", 
    "changeFilter", 
    "changeSearchNameVehicle", 
    "switchCarouselType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.as_setStateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.as_showCounterS

- Kind: method
- Signature: (self, countText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.changeFilter

- Kind: method
- Signature: (self, groupId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.changeSearchNameVehicle

- Kind: method
- Signature: (self, inputText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.switchCarouselType

- Kind: method
- Signature: (self, selected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.common.filter_popover.VEHICLE_CAROUSEL_COUNTERS_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.common.filter_popover.VEHICLE_CLASS_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_VehiclesFilterPopover__getRoleVO", 
    "_VehiclesFilterPopover__getRolesLabel", 
    "_VehiclesFilterPopover__getSeenEnties", 
    "_VehiclesFilterPopover__getSelectedVehType", 
    "_VehiclesFilterPopover__markAsSeen", 
    "_VehiclesFilterPopover__onCarouselSwitched", 
    "_dispose", 
    "_generateMapping", 
    "_getInitialVO", 
    "_getUpdateVO", 
    "_packSpecial", 
    "_update", 
    "changeFilter", 
    "changeSearchNameVehicle", 
    "itemsCache", 
    "setTankCarousel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__getRoleVO

- Kind: method
- Signature: (role, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__getRolesLabel

- Kind: method
- Signature: (vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__getSeenEnties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__getSelectedVehType

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__markAsSeen

- Kind: method
- Signature: (self, entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__onCarouselSwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._generateMapping

- Kind: method
- Signature: (cls, hasRented, hasEvent, hasRoles, hasCustomization, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._getInitialVO

- Kind: method
- Signature: (self, filters, xpRateMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._getUpdateVO

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._packSpecial

- Kind: method
- Signature: (self, entry, filterCtx, isSelected, tooltipRes, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover.changeFilter

- Kind: method
- Signature: (self, sectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover.changeSearchNameVehicle

- Kind: method
- Signature: (self, inputText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover.setTankCarousel

- Kind: method
- Signature: (self, carousel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover._CAPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 195, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.common.filter_popover._CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover._CAPS"
}

### gui.Scaleform.daapi.view.common.filter_popover._CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover._CAPS"
}

### gui.Scaleform.daapi.view.common.filter_popover._CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover._CAPS"
}

### gui.Scaleform.daapi.view.common.filter_popover._CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover._CAPS"
}

### gui.Scaleform.daapi.view.common.filter_popover._CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover._CAPS"
}

### gui.Scaleform.daapi.view.common.filter_popover._logger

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

### gui.Scaleform.daapi.view.common.filter_popover._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.filter_popover.getButtonsAssetPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.filter_popover.getCustomizationTypeAssetPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.filter_popover.getFilterPopoverSetupContexts

- Kind: function
- Signature: (xpRateMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.filter_popover.getLevelsAssetPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.filter_popover.getNationsFilterAssetPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.filter_popover.getVehicleTypeAssetPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.filter_popover.isVehicleFilterNew

- Kind: function
- Signature: (entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.filter_popover.level

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.common.filter_popover.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.filter_popover.toRomanRangeString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.filter_popover.viewvalues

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

- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.BattlePassCarouselFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.BattlePassCarouselFilterPopover._generateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.BattlePassCarouselFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.BattlePassCarouselFilterPopover._getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.BattlePassCarouselFilterPopover — INHERITS → gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.BattlePassFilterConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.CustomizationButtons — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.CustomizationHangarVehicleFilterLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.CustomizationHangarVehicleFilterLogger.onFilterButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.CustomizationHangarVehicleFilterLogger — INHERITS → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.CustomizationHangarVehicleFilterLogger — INHERITS → uilogging.customization_3d_objects.logger._TutorialMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.CustomizationViewKeys — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.FILTER_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.FILTER_POPOVER_SECTION — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.FilterSetupContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover._getBaseSpecialsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover._getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover — INHERITS → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.sfController (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.SETTINGS_SECTIONS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover._generateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover._getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover — INHERITS → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.TANK_CAROUSEL_FILTER — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.TANK_CAROUSEL_FILTER.getRolesLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TANK_CAROUSEL_FILTER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.as_setStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.as_showCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.changeSearchNameVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.switchCarouselType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._generateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._getBaseSpecialsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._hasClanWarsVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._readRowCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._saveRowCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover.switchCarouselType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover — INHERITS → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.VEHICLE_CLASS_NAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__getRoleVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__getRolesLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__getSeenEnties (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__getSelectedVehType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__markAsSeen (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__onCarouselSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._generateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._getUpdateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._packSpecial (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover.changeSearchNameVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover.setTankCarousel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover — INHERITS → gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover._CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover._CAPS.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover._CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover._CAPS.checkAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover._CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover._CAPS.checkAny (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover._CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover._CAPS.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover._CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.filter_popover._CAPS.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.filter_popover — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.filter_popover — IMPORTS → constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.filter_popover — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.filter_popover — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.filter_popover — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.filter_popover — IMPORTS → itertools (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.filter_popover — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.filter_popover — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:33Z | runtime_introspection | Read-only REPL inventory: 374 symbols and 368 relationships.
