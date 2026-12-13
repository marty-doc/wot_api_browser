# gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel runtime API

- Module: gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:51Z
- Symbols: 619
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "AccountSettings", 
    "Area", 
    "BigWorld", 
    "BillPopoverButtons", 
    "C11nId", 
    "CUSTOMIZATION_SECTION", 
    "CUSTOMIZATION_STYLE_ITEMS_VISITED", 
    "CUSTOMIZATION_TABS_VISITED", 
    "CustomizationBottomPanel", 
    "CustomizationBottomPanelLogger", 
    "CustomizationBottomPanelMeta", 
    "CustomizationButtons", 
    "CustomizationCarouselDataProvider", 
    "CustomizationCarouselDataVO", 
    "CustomizationModeSource", 
    "CustomizationModes", 
    "CustomizationTabs", 
    "CustomizationViewKeys", 
    "FilterAliases", 
    "FilterTypes", 
    "GUI_ITEM_TYPE", 
    "GUI_SETTINGS", 
    "ICustomizationService", 
    "IEventsCache", 
    "IItemsCache", 
    "ISettingsCore", 
    "ITEM_PRICE_EMPTY", 
    "ITEM_TYPES", 
    "Money", 
    "OnceOnlyHints", 
    "PROJECTION_DECAL_HINT_SHOWN_FIELD", 
    "ProjectionDecalComponent", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "TOOLTIPS", 
    "VEHICLE_CUSTOMIZATION", 
    "VIEW_ALIAS", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "buildCustomizationItemDataVO", 
    "checkSlotsFilling", 
    "comparisonKey", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "getItemPricesVO", 
    "getMoneyVO", 
    "getMultiSlot", 
    "getTotalPurchaseInfo", 
    "icons", 
    "isItemUsedUp", 
    "makeTooltip", 
    "namedtuple", 
    "partial", 
    "showBrowserOverlayView", 
    "showVehiclesSidebarDialogWindow", 
    "text_styles", 
    "typing", 
    "vehicleHasSlot", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Area

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "MISC", 
    "TANK_PARTS"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartIndexes"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.BillPopoverButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CUSTOMIZATION_CLEAR", 
    "CUSTOMIZATION_CLEAR_LOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

C11nId(areaId, slotType, regionIdx)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "areaId", 
    "regionIdx", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new C11nId object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new C11nId object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId.areaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId.regionIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId.slotType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CUSTOMIZATION_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CUSTOMIZATION_STYLE_ITEMS_VISITED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CUSTOMIZATION_TABS_VISITED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "_CustomizationBottomPanel__buildCustomizationCarouselDataVO", 
    "_CustomizationBottomPanel__changeMode", 
    "_CustomizationBottomPanel__clearFilter", 
    "_CustomizationBottomPanel__getDecalSlotMessage", 
    "_CustomizationBottomPanel__getFallbackMessage", 
    "_CustomizationBottomPanel__getFilterMessage", 
    "_CustomizationBottomPanel__getItemFilter", 
    "_CustomizationBottomPanel__getItemTabsData", 
    "_CustomizationBottomPanel__getNoAttachementMessage", 
    "_CustomizationBottomPanel__getNoDecalMessage", 
    "_CustomizationBottomPanel__getNoStatTrackersMessage", 
    "_CustomizationBottomPanel__getUnsupportAttachementMessage", 
    "_CustomizationBottomPanel__hideBill", 
    "_CustomizationBottomPanel__makeBillLine", 
    "_CustomizationBottomPanel__makeButton", 
    "_CustomizationBottomPanel__onCacheResync", 
    "_CustomizationBottomPanel__onCarouselFiltered", 
    "_CustomizationBottomPanel__onChangesCanceled", 
    "_CustomizationBottomPanel__onComponentChanged", 
    "_CustomizationBottomPanel__onFilterPopoverClosed", 
    "_CustomizationBottomPanel__onGetItemBackToHand", 
    "_CustomizationBottomPanel__onInstallNextCarouselItem", 
    "_CustomizationBottomPanel__onItemSelected", 
    "_CustomizationBottomPanel__onItemUnselected", 
    "_CustomizationBottomPanel__onItemsInstalled", 
    "_CustomizationBottomPanel__onItemsRemoved", 
    "_CustomizationBottomPanel__onModeChanged", 
    "_CustomizationBottomPanel__onProjectionDecalOnlyOnceHintHidden", 
    "_CustomizationBottomPanel__onProjectionDecalOnlyOnceHintShown", 
    "_CustomizationBottomPanel__onSeasonChanged", 
    "_CustomizationBottomPanel__onSlotSelected", 
    "_CustomizationBottomPanel__onSlotUnselected", 
    "_CustomizationBottomPanel__onTabChanged", 
    "_CustomizationBottomPanel__onVehicleChanged", 
    "_CustomizationBottomPanel__processBillDataPurchaseItems", 
    "_CustomizationBottomPanel__rebuildCarousel", 
    "_CustomizationBottomPanel__refreshHotFilters", 
    "_CustomizationBottomPanel__resetTabs", 
    "_CustomizationBottomPanel__scrollToItem", 
    "_CustomizationBottomPanel__scrollToNewItem", 
    "_CustomizationBottomPanel__setBottomPanelBillData", 
    "_CustomizationBottomPanel__setFooterInitData", 
    "_CustomizationBottomPanel__setNotificationCounters", 
    "_CustomizationBottomPanel__showBill", 
    "_CustomizationBottomPanel__updateHelpMessage", 
    "_CustomizationBottomPanel__updateHints", 
    "_CustomizationBottomPanel__updatePopoverBtn", 
    "_CustomizationBottomPanel__updateSelection", 
    "_CustomizationBottomPanel__updateStageSwitcherVisibility", 
    "_CustomizationBottomPanel__updateStyleLabel", 
    "_CustomizationBottomPanel__updateTabs", 
    "_CustomizationBottomPanel__updateVehiclesSidebarBtn", 
    "_CustomizationBottomPanel__updatefilterFallbackData", 
    "_carouseItemWrapper", 
    "_dispose", 
    "_populate", 
    "blinkCounter", 
    "carouselItems", 
    "eventsCache", 
    "getDp", 
    "getEnabledTabs", 
    "getVisibleTabs", 
    "isItemUnsuitable", 
    "itemsCache", 
    "onEditItem", 
    "onItemIsNewAnimationShown", 
    "onSelectHotFilter", 
    "onSelectItem", 
    "refreshFilterData", 
    "resetFilter", 
    "service", 
    "settingsCore", 
    "showGroupFromTab", 
    "showVehiclesSideBar", 
    "showVideo", 
    "switchMode"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CustomizationBottomPanelMeta.CustomizationBottomPanelMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__buildCustomizationCarouselDataVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__changeMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__clearFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getDecalSlotMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getFallbackMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getFilterMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getItemFilter

- Kind: method
- Signature: (self, tabId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getItemTabsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getNoAttachementMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getNoDecalMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getNoStatTrackersMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getUnsupportAttachementMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__hideBill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__makeBillLine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__makeButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onCacheResync

- Kind: method
- Signature: (self, reason, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onCarouselFiltered

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onChangesCanceled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onComponentChanged

- Kind: method
- Signature: (self, slotId, refreshCarousel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onFilterPopoverClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onGetItemBackToHand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onInstallNextCarouselItem

- Kind: method
- Signature: (self, reverse)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onItemSelected

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onItemUnselected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onItemsInstalled

- Kind: method
- Signature: (self, item, slotId, season, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onItemsRemoved

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onModeChanged

- Kind: method
- Signature: (self, modeId, prevModeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onProjectionDecalOnlyOnceHintHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onProjectionDecalOnlyOnceHintShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onSeasonChanged

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onSlotSelected

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onSlotUnselected

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onTabChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__processBillDataPurchaseItems

- Kind: method
- Signature: (self, purchseItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__rebuildCarousel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__refreshHotFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__resetTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__scrollToItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__scrollToNewItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__setBottomPanelBillData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__setFooterInitData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__setNotificationCounters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__showBill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateHelpMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updatePopoverBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateStageSwitcherVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateStyleLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateVehiclesSidebarBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updatefilterFallbackData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._carouseItemWrapper

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.blinkCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.carouselItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.getDp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.getEnabledTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.getVisibleTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.isItemUnsuitable

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.onEditItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.onItemIsNewAnimationShown

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.onSelectHotFilter

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.onSelectItem

- Kind: method
- Signature: (self, index, intCD, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.refreshFilterData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.resetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.showGroupFromTab

- Kind: method
- Signature: (self, groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.showVehiclesSideBar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.showVideo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.switchMode

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_CustomizationBottomPanelLogger__ctx", 
    "_CustomizationBottomPanelLogger__getCarouselState", 
    "_CustomizationBottomPanelLogger__needToLogFilterClick", 
    "_CustomizationBottomPanelLogger__service", 
    "onButtonClick", 
    "onHintButtonClick", 
    "onPrimaryFilterClick", 
    "onTabOpened", 
    "onViewClose", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger", 
    "uilogging.customization_3d_objects.logger._TutorialMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger._CustomizationBottomPanelLogger__getCarouselState

- Kind: method
- Signature: (self, tabId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger._CustomizationBottomPanelLogger__needToLogFilterClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onButtonClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onHintButtonClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onPrimaryFilterClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onTabOpened

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onViewClose

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onViewOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "as_getDataProviderS", 
    "as_hideBillS", 
    "as_playFilterBlinkS", 
    "as_scrollToSlotS", 
    "as_setBottomPanelInitDataS", 
    "as_setBottomPanelPriceStateS", 
    "as_setBottomPanelTabsDataS", 
    "as_setCarouselDataS", 
    "as_setCarouselFiltersDataS", 
    "as_setCarouselInfoLabelDataS", 
    "as_setFilterDataS", 
    "as_setFilterFallbackDataS", 
    "as_setItemsPopoverBtnEnabledS", 
    "as_setNotificationCountersS", 
    "as_setProjectionDecalHintVisibilityS", 
    "as_setStageSwitcherVisibilityS", 
    "as_setVehiclesSidebarBtnVisibilityS", 
    "as_showBillS", 
    "as_showPopoverBtnS", 
    "as_updateEscHelpMessageS", 
    "onEditItem", 
    "onItemIsNewAnimationShown", 
    "onSelectHotFilter", 
    "onSelectItem", 
    "refreshFilterData", 
    "resetFilter", 
    "showBuyWindow", 
    "showGroupFromTab", 
    "showVehiclesSideBar", 
    "showVideo", 
    "switchMode"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_getDataProviderS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_hideBillS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_playFilterBlinkS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_scrollToSlotS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setBottomPanelInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setBottomPanelPriceStateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setBottomPanelTabsDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setCarouselDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setCarouselFiltersDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setCarouselInfoLabelDataS

- Kind: method
- Signature: (self, text, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setFilterDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setFilterFallbackDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setItemsPopoverBtnEnabledS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setNotificationCountersS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setProjectionDecalHintVisibilityS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setStageSwitcherVisibilityS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setVehiclesSidebarBtnVisibilityS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_showBillS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_showPopoverBtnS

- Kind: method
- Signature: (self, alias, src, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_updateEscHelpMessageS

- Kind: method
- Signature: (self, visibility)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.onEditItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.onItemIsNewAnimationShown

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.onSelectHotFilter

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.onSelectItem

- Kind: method
- Signature: (self, index, intCD, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.refreshFilterData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.resetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.showBuyWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.showGroupFromTab

- Kind: method
- Signature: (self, groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.showVehiclesSideBar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.showVideo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.switchMode

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationButtons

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "_CustomizationCarouselDataProvider__createFilterCriteria", 
    "_CustomizationCarouselDataProvider__createSortCriteria", 
    "_CustomizationCarouselDataProvider__getSelectedGroupIdx", 
    "_CustomizationCarouselDataProvider__initFilters", 
    "_CustomizationCarouselDataProvider__service", 
    "_CustomizationCarouselDataProvider__setSelectedGroupIdx", 
    "_CustomizationCarouselDataProvider__updateCarouselData", 
    "_CustomizationCarouselDataProvider__updateSelection", 
    "_CustomizationCarouselDataProvider__updateSwitchers", 
    "_dispose", 
    "buildList", 
    "clearFilter", 
    "collection", 
    "emptyItem", 
    "getAppliedItems", 
    "getArrowsData", 
    "getBaseStyleItems", 
    "getBookmarskData", 
    "getCarouselData", 
    "getDependentItems", 
    "getEnabledTabs", 
    "getFilterData", 
    "getItemIndexHandler", 
    "getItemSizeData", 
    "getItemsData", 
    "getNextItem", 
    "getShowSeparatorsData", 
    "getVisibleTabs", 
    "hasAppliedFilter", 
    "invalidateFilteredItems", 
    "invalidateItems", 
    "isFilterApplied", 
    "itemCount", 
    "onModeChanged", 
    "processDependentParams", 
    "pyGetSelectedIdx", 
    "refresh", 
    "selectItem", 
    "sortedCollection", 
    "totalItemCount", 
    "updateCarouselFilter", 
    "updateSelectedGroup"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__createFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__createSortCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__getSelectedGroupIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__initFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__setSelectedGroupIdx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateCarouselData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateSelection

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateSwitchers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.buildList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.clearFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getAppliedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getArrowsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getBaseStyleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getBookmarskData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getCarouselData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getDependentItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getEnabledTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getFilterData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getItemIndexHandler

- Kind: method
- Signature: (self, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getItemSizeData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getItemsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getNextItem

- Kind: method
- Signature: (self, reverse)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getShowSeparatorsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getVisibleTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.hasAppliedFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.invalidateFilteredItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.invalidateItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.isFilterApplied

- Kind: method
- Signature: (self, filterType, *alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.itemCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.onModeChanged

- Kind: method
- Signature: (self, modeId, prevModeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.processDependentParams

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.selectItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.sortedCollection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.totalItemCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.updateCarouselFilter

- Kind: method
- Signature: (self, filterType, value, *alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.updateSelectedGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CustomizationCarouselDataVO(displayString, isZeroCount, shouldShow, itemLayoutSize, bookmarks, arrows, showSeparators)

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "arrows", 
    "bookmarks", 
    "displayString", 
    "isZeroCount", 
    "itemLayoutSize", 
    "shouldShow", 
    "showSeparators"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationCarouselDataVO object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationCarouselDataVO object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.arrows

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.bookmarks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.displayString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.isZeroCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.itemLayoutSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.shouldShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.showSeparators

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationModeSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BOTTOM_PANEL", 
    "CAROUSEL", 
    "CONTEXT_MENU", 
    "NOTIFICATION", 
    "PROPERTIES_SHEET", 
    "REWARD_WINDOW", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationModes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "BASE", 
    "BASE_STYLES", 
    "CUSTOM", 
    "STYLES", 
    "STYLE_2D", 
    "STYLE_2D_EDITABLE", 
    "STYLE_3D"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ALL", 
    "ALWAYS_ENABLED", 
    "ATTACHMENTS", 
    "CAMOUFLAGES", 
    "DEFAULT", 
    "EMBLEMS", 
    "INSCRIPTIONS", 
    "ITEM_TYPES", 
    "MODES", 
    "MODIFICATIONS", 
    "PAINTS", 
    "PROJECTION_DECALS", 
    "REGIONS", 
    "SLOT_TYPES", 
    "STAT_TRACKERS", 
    "STYLES", 
    "STYLES_2D", 
    "STYLES_3D", 
    "TABS_WITH_RARITY", 
    "TAB_NAMES", 
    "TAB_TO_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationViewKeys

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.FilterAliases

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EDITABLE_STYLES", 
    "FANTASTICAL", 
    "HISTORIC", 
    "LOCKED", 
    "NON_EDITABLE_STYLES", 
    "NON_HISTORIC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.FilterTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "APPLIED", 
    "EDITABLE_STYLES", 
    "FORMFACTORS", 
    "HISTORIC", 
    "INVENTORY", 
    "PROGRESSION", 
    "RARITY", 
    "USED_UP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 165, 
  "attribute_names": [
    "AMMOBAY_NAME", 
    "BATTLEABILITY_NAME", 
    "BATTLEBOOSTER_NAME", 
    "CHASSIS_DESC", 
    "CHASSIS_NAME", 
    "CHASSIS_TAGS", 
    "CREWSKINS_ITEMTYPE_COMMON", 
    "CREWSKINS_ITEMTYPE_EPIC", 
    "CREWSKINS_ITEMTYPE_RARE", 
    "CUSTOMIZATION_ATTACHMENT", 
    "CUSTOMIZATION_ATTACHMENT_RARITY", 
    "CUSTOMIZATION_CAMOUFLAGE", 
    "CUSTOMIZATION_DECAL", 
    "CUSTOMIZATION_EMBLEM", 
    "CUSTOMIZATION_ENUM", 
    "CUSTOMIZATION_INSCRIPTION", 
    "CUSTOMIZATION_MODIFICATION", 
    "CUSTOMIZATION_OUTFIT", 
    "CUSTOMIZATION_PAINT", 
    "CUSTOMIZATION_PERSONALNUMBER_1", 
    "CUSTOMIZATION_PERSONALNUMBER_2", 
    "CUSTOMIZATION_PERSONALNUMBER_3", 
    "CUSTOMIZATION_PLURAL_ATTACHMENT", 
    "CUSTOMIZATION_PLURAL_CAMOUFLAGE", 
    "CUSTOMIZATION_PLURAL_CUSTOMSTYLE", 
    "CUSTOMIZATION_PLURAL_DECAL", 
    "CUSTOMIZATION_PLURAL_EMBLEM", 
    "CUSTOMIZATION_PLURAL_ENUM", 
    "CUSTOMIZATION_PLURAL_INSCRIPTION", 
    "CUSTOMIZATION_PLURAL_MODIFICATION", 
    "CUSTOMIZATION_PLURAL_OUTFIT", 
    "CUSTOMIZATION_PLURAL_PAINT", 
    "CUSTOMIZATION_PLURAL_PERSONALNUMBER", 
    "CUSTOMIZATION_PLURAL_PROJECTIONDECAL", 
    "CUSTOMIZATION_PLURAL_STATTRACKER", 
    "CUSTOMIZATION_PLURAL_UNCUSTOMSTYLE", 
    "CUSTOMIZATION_PROJECTIONDECAL", 
    "CUSTOMIZATION_STATTRACKER", 
    "CUSTOMIZATION_STYLE", 
    "DUALGUN_NAME", 
    "ENGINE_DESC", 
    "ENGINE_NAME", 
    "ENGINE_TAGS", 
    "EQUIPMENT_DESC", 
    "EQUIPMENT_NAME", 
    "EQUIPMENT_TAGS", 
    "FUELTANK_NAME", 
    "FUEL_TANK_DESC", 
    "FUEL_TANK_NAME", 
    "FUEL_TANK_TAGS", 
    "GUN_DESC", 
    "GUN_NAME", 
    "GUN_TAGS", 
    "MARKER_IGR", 
    "OPTIONALDEVICE_DESC", 
    "OPTIONALDEVICE_NAME", 
    "OPTIONALDEVICE_TAGS", 
    "RADIO_DESC", 
    "RADIO_NAME", 
    "RADIO_TAGS", 
    "SHELL_DIMENSION_INCH", 
    "SHELL_DIMENSION_MM", 
    "SHELL_DIMENSION_SM", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING_CR", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING_HE", 
    "SHELL_KINDSABBREVIATION_ENUM", 
    "SHELL_KINDSABBREVIATION_HIGH_EXPLOSIVE", 
    "SHELL_KINDSABBREVIATION_HOLLOW_CHARGE", 
    "SHELL_KINDS_ARMOR_PIERCING", 
    "SHELL_KINDS_ARMOR_PIERCING_CR", 
    "SHELL_KINDS_ARMOR_PIERCING_HE", 
    "SHELL_KINDS_HIGH_EXPLOSIVE", 
    "SHELL_KINDS_HOLLOW_CHARGE", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING_CR", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING_HE", 
    "SHELL_KINDS_UPPERCASE_HIGH_EXPLOSIVE", 
    "SHELL_KINDS_UPPERCASE_HOLLOW_CHARGE", 
    "SHELL_NAME", 
    "SHOT_DESC", 
    "SHOT_NAME", 
    "SHOT_TAGS", 
    "SURVEYINGDEVICE_NAME", 
    "TANKMAN_GENDER_MAN", 
    "TANKMAN_GENDER_WOMAN", 
    "TANKMAN_ROLES_COMMANDER", 
    "TANKMAN_ROLES_DRIVER", 
    "TANKMAN_ROLES_ENUM", 
    "TANKMAN_ROLES_FEMALE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_RADIOMAN", 
    "TANKMAN_ROLES_GUNNER", 
    "TANKMAN_ROLES_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_COMMANDER", 
    "TANKMAN_ROLES_OBJECTIVECASE_DRIVER", 
    "TANKMAN_ROLES_OBJECTIVECASE_GUNNER", 
    "TANKMAN_ROLES_OBJECTIVECASE_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_COMMANDER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_DRIVER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_GUNNER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_RADIOMAN", 
    "TANKMAN_ROLES_POSSESSIVECASE_COMMANDER", 
    "TANKMAN_ROLES_POSSESSIVECASE_DRIVER", 
    "TANKMAN_ROLES_POSSESSIVECASE_GUNNER", 
    "TANKMAN_ROLES_POSSESSIVECASE_LOADER", 
    "TANKMAN_ROLES_POSSESSIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_RADIOMAN", 
    "TANKMAN_SKILLS_ENUM", 
    "TANKMAN_SKILLS_MAIN", 
    "TANKMAN_SKILLS_TYPE_ENUM", 
    "TANKMAN_SKILLS_TYPE_PERK", 
    "TANKMAN_SKILLS_TYPE_PERK_COMMON", 
    "TANKMAN_SKILLS_TYPE_PERK_SHORT", 
    "TANKMAN_SKILLS_TYPE_SKILL", 
    "TANKMAN_SKILLS_TYPE_SKILL_SHORT", 
    "TANKMAN_SKILL_NOT_BE_USED", 
    "TRACK_NAME", 
    "TURRETROTATOR_NAME", 
    "TURRET_DESC", 
    "TURRET_NAME", 
    "TURRET_TAGS", 
    "TWINGUN_NAME", 
    "VEHICLE_DESC", 
    "VEHICLE_NAME", 
    "VEHICLE_TAGS_AT_SPG_DESC", 
    "VEHICLE_TAGS_AT_SPG_NAME", 
    "VEHICLE_TAGS_HEAVY_TANK_DESC", 
    "VEHICLE_TAGS_HEAVY_TANK_NAME", 
    "VEHICLE_TAGS_LIGHT_TANK_DESC", 
    "VEHICLE_TAGS_LIGHT_TANK_NAME", 
    "VEHICLE_TAGS_MEDIUM_TANK_DESC", 
    "VEHICLE_TAGS_MEDIUM_TANK_NAME", 
    "VEHICLE_TAGS_SPG_DESC", 
    "VEHICLE_TAGS_SPG_NAME", 
    "WHEEL_NAME", 
    "customization", 
    "customizationPlural", 
    "shell_kindsabbreviation", 
    "tankman_roles", 
    "tankman_skills", 
    "tankman_skills_type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.customization

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.customizationPlural

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.shell_kindsabbreviation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.tankman_roles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.tankman_skills

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.tankman_skills_type

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.OnceOnlyHints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.PROJECTION_DECAL_HINT_SHOWN_FIELD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "customType", 
    "doubleSided", 
    "fields", 
    "id", 
    "isFilled", 
    "isMirroredHorizontally", 
    "isMirroredVertically", 
    "matchingTag", 
    "options", 
    "position", 
    "preview", 
    "progressionLevel", 
    "rotation", 
    "scale", 
    "scaleFactorId", 
    "showOn", 
    "slotId", 
    "tags", 
    "tintColor"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent.isMirroredHorizontally

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent.isMirroredVertically

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent.matchingTag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11427, 
  "attribute_names": [
    "ATTACHMENT_AERIAL_ADVANCE", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_244_BP21_GB_BROWNING", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_244_BP21_GB_BROWNING_DESCRIPTION", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_245_BP21_GB_RADAR", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_246_BP21_GB_TYPEF", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_247_BP21_GB_MARKI", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_248_BP21_GB_MARKV", 
    "ATTACHMENT_AIR_DEFENSE_SUITE", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_249_BP21_J_MACHINEGUN", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_249_BP21_J_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_250_BP21_J_SEARCHLIGHT", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_251_BP21_J_CANNON", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_252_BP21_J_WIRE", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_253_BP21_J_MACHINEGUN", 
    "ATTACHMENT_ALLIANCE_ARSENAL", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_100_WT_ELECTRICPARTS", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_101_WT_CONTAINER", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_102_WT_MILITARYBATTERIES", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_98_WT_CAMERA", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_99_WT_MACHINEGUN", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_99_WT_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_ALTERED_ATTACHMENTS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_214_LS_OPTICALDEVICE", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_215_LS_MACHINEGUNN", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_216_LS_GASBALOONS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_216_LS_GASBALOONS_DESCRIPTION", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_217_LS_BARRELS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_218_LS_WINCH", 
    "ATTACHMENT_ANOMALY_ARMORY", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_46_LS_TV_01", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_47_LS_TV_02", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_48_LS_BARBED_WIRE", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_49_LS_ROAD_SIGNS", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_50_LS_MIRIUM_COLLECTOR", 
    "ATTACHMENT_ANTIQUE_ODDITIES", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_26_MYSTIC_MIRROR", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_27_MYSTIC_MYSTICAL_THINGS", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_28_MYSTIC_MONKEY", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_29_MYSTIC_SUITCASES", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_30_MYSTIC_TELESCOPE", 
    "ATTACHMENT_ARMIESA", 
    "ATTACHMENT_ARMIESA_CUS_133_ARMIESA_MILITARYSTUFF", 
    "ATTACHMENT_ARMIESA_CUS_135_ARMIESA_PROJECTOR", 
    "ATTACHMENT_ARMIESA_CUS_57_ARMIESA_MACHINEGUN", 
    "ATTACHMENT_ARMIESA_CUS_58_ARMIESA_AMMOCRATES", 
    "ATTACHMENT_ARMIESA_CUS_60_ARMIESA_BAZOOKA", 
    "ATTACHMENT_AVIATION", 
    "ATTACHMENT_AVIATION_CUS_123_AVIATION_RADAR", 
    "ATTACHMENT_AVIATION_CUS_123_AVIATION_RADAR_DESCRIPTION", 
    "ATTACHMENT_AVIATION_CUS_124_AVIATION_CAMERA", 
    "ATTACHMENT_AVIATION_CUS_125_AVIATION_BOMB", 
    "ATTACHMENT_AVIATION_CUS_126_AVIATION_TURRET", 
    "ATTACHMENT_AVIATION_CUS_127_AVIATION_PROPELLERS", 
    "ATTACHMENT_BENEDICTS_GADGETS", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_146_CS_RADAR", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_147_CS_ENIGMAMACHINE", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_148_CS_RECORDINGEQUIPMENT", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_149_CS_TURINGMACHINE", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_56_ARMIESA_SEARCHLIGHT", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_56_ARMIESA_SEARCHLIGHT_DESCRIPTION", 
    "ATTACHMENT_BEYOND_PANDORA", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_36_FGM_MACHINEGUN", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_36_FGM_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_37_FGM_PROJECTOR", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_38_FGM_LUGGAGE", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_39_FGM_FILTERUNIT", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_40_FGM_WINCH", 
    "ATTACHMENT_BIRTHDAY_BASH", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_103_A15_MOUSE_MASCOT", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_103_A15_MOUSE_MASCOT_DESCRIPTION", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_104_A15_DEER_MASCOT", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_105_A15_SAFE", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_106_A15_CINEMA_SET", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_107_A15_TANK_BUILDER_SET", 
    "ATTACHMENT_CARNIVAL_CURIOUS", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_204_JACK_IN_THE_BOX", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_205_CIRCUS_CANNON", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_206_BUMPER_CAR", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_207_CAROUSEL_HORSE", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_208_SHOOTING_GALLERY", 
    "ATTACHMENT_CELESTIAL", 
    "ATTACHMENT_CELESTIAL_CUS_108_CELESTIAL_BANNER", 
    "ATTACHMENT_CELESTIAL_CUS_109_CELESTIAL_BELL", 
    "ATTACHMENT_CELESTIAL_CUS_109_CELESTIAL_BELL_DESCRIPTION", 
    "ATTACHMENT_CELESTIAL_CUS_110_CELESTIAL_CANNON", 
    "ATTACHMENT_CELESTIAL_CUS_111_CELESTIAL_CHEST", 
    "ATTACHMENT_CELESTIAL_CUS_112_CELESTIAL_XUNLEICHONG", 
    "ATTACHMENT_CELESTIAL_FLAME", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_170_LUNAR_HORSE", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_171_LUNAR_FIREWORKS", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_171_LUNAR_FIREWORKS_DESCRIPTION", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_172_LUNAR_DRUMS", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_173_LUNAR_DRAGON", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_174_LUNAR_TREE", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_229_CHALLENGES_INSIGNIA", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_229_CHALLENGES_INSIGNIA_DESCRIPTION", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_230_CHALLENGES_TROPHY", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_231_CHALLENGES_BREACH", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_232_CHALLENGES_ORDER", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_233_CHALLENGES_ARMOR", 
    "ATTACHMENT_COVERT_OPERATIONS", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_279_PM3_LOCATOR", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_279_PM3_LOCATOR_DESCRIPTION", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_280_PM3_LASER", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_281_PM3_RIFLE", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_282_PM3_ATGW", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_283_PM3_M47", 
    "ATTACHMENT_DARK_TOWER_TROPHIES", 
    "ATTACHMENT_DARK_TOWER_TROPHIES_CUS_290_HW_MAGNETICHARPOON", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_309_CLASSIC_HUD", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_309_CLASSIC_HUD_DESCRIPTION", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_310_DOOM_ORNAMENT", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_311_CHAINGUN", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_312_DEMON_DISPOSAL_KIT", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_313_MARINES_STASH", 
    "ATTACHMENT_DRAGON_VANGUARD", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_12_ASIA_DRAGON_HEAD", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_12_ASIA_DRAGON_HEAD_DESCRIPTION", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_13_ASIA_SHIELD_WITH_WEAPON", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_14_ASIA_DRAGON_WEAPON", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_15_ASIA_ARROW_THROWER", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_16_ASIA_BATTERING_RAM", 
    "ATTACHMENT_ECHOES_FROM_BEYOND", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_41_FGM_PHOTOGUN", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_42_FGM_MACHINEGUN", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_43_FGM_CANISTERS", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_44_FGM_MIRIUMCONTAINER", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_45_FGM_BROKENCONTAINER", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_45_FGM_BROKENCONTAINER_DESCRIPTION", 
    "ATTACHMENT_ENGINEERS_INVENTIONS", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_93_WT_PROJECTOR", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_94_WT_ELECTRICGUN", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_95_WT_BATTERIES", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_96_WT_COPPERDEVICE", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_97_WT_ELECTRICCONTAINER", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_97_WT_ELECTRICCONTAINER_DESCRIPTION", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_239_JM_CAMERA", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_240_JM_GRAMOPHONE", 
    "ATTACHMENT_

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getBonusName

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getElementBonusDesc

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getMapName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSeasonName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSeasonSelectedName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText

- Kind: method
- Signature: (cls, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription

- Kind: method
- Signature: (cls, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSheetSeasonName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSheetVehPartName

- Kind: method
- Signature: (cls, elementType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getShortBonusName

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.buildCustomizationItemDataVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.checkSlotsFilling

- Kind: function
- Signature: (outfit, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.comparisonKey

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.g_clientUpdateManager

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.getItemPricesVO

- Kind: function
- Signature: (*itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.getMoneyVO

- Kind: function
- Signature: (moneyObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.getMultiSlot

- Kind: function
- Signature: (outfit, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.getTotalPurchaseInfo

- Kind: function
- Signature: (purchaseItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.isItemUsedUp

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.partial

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

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.showBrowserOverlayView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.showVehiclesSidebarDialogWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.vehicleHasSlot

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.viewvalues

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

- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Area — INHERITS → vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.BillPopoverButtons — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.C11nId — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger._CustomizationBottomPanelLogger__getCarouselState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger._CustomizationBottomPanelLogger__needToLogFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onHintButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onPrimaryFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onTabOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onViewClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger.onViewOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger — INHERITS → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelLogger — INHERITS → uilogging.customization_3d_objects.logger._TutorialMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_getDataProviderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_hideBillS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_playFilterBlinkS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_scrollToSlotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setBottomPanelInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setBottomPanelPriceStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setBottomPanelTabsDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setCarouselDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setCarouselFiltersDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setCarouselInfoLabelDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setFilterDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setFilterFallbackDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setItemsPopoverBtnEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setNotificationCountersS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setProjectionDecalHintVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setStageSwitcherVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_setVehiclesSidebarBtnVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_showBillS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_showPopoverBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.as_updateEscHelpMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.onEditItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.onItemIsNewAnimationShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.onSelectHotFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.onSelectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.refreshFilterData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.resetFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.showBuyWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.showGroupFromTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.showVehiclesSideBar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.showVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta.switchMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__buildCustomizationCarouselDataVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__changeMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__clearFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getDecalSlotMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getFallbackMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getFilterMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getItemFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getItemTabsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getNoAttachementMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getNoDecalMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getNoStatTrackersMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__getUnsupportAttachementMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__hideBill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__makeBillLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__makeButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onCarouselFiltered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onChangesCanceled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onComponentChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onFilterPopoverClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onGetItemBackToHand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onInstallNextCarouselItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onItemSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onItemUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onItemsInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onItemsRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onProjectionDecalOnlyOnceHintHidden (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onProjectionDecalOnlyOnceHintShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onSeasonChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onSlotSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onSlotUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onTabChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__processBillDataPurchaseItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__rebuildCarousel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__refreshHotFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__resetTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__scrollToItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__scrollToNewItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__setBottomPanelBillData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__setFooterInitData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__setNotificationCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__showBill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateHelpMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updatePopoverBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateSelection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateStageSwitcherVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateStyleLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updateVehiclesSidebarBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._CustomizationBottomPanel__updatefilterFallbackData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._carouseItemWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.blinkCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.getDp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.getEnabledTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.getVisibleTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.isItemUnsuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.onEditItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.onItemIsNewAnimationShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.onSelectHotFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.onSelectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.refreshFilterData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.resetFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.showGroupFromTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.showVehiclesSideBar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.showVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.switchMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel.carouselItems (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationBottomPanel — INHERITS → gui.Scaleform.daapi.view.meta.CustomizationBottomPanelMeta.CustomizationBottomPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationButtons — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__createFilterCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__createSortCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__getSelectedGroupIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__initFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__setSelectedGroupIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateCarouselData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateSelection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._CustomizationCarouselDataProvider__updateSwitchers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.clearFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getArrowsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getBaseStyleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getBookmarskData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getCarouselData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getDependentItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getEnabledTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getFilterData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getItemIndexHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getItemSizeData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getItemsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getNextItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getShowSeparatorsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.getVisibleTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.hasAppliedFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.invalidateFilteredItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.invalidateItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.isFilterApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.onModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.processDependentParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.updateCarouselFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.updateSelectedGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.itemCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider.totalItemCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.arrows (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.bookmarks (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.displayString (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.isZeroCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.itemLayoutSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.shouldShow (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO.showSeparators (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationCarouselDataVO — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationModeSource — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationModes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.CustomizationViewKeys — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.FilterAliases — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.FilterTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.customization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.customizationPlural (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.shell_kindsabbreviation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.tankman_roles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.tankman_skills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES.tankman_skills_type (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ITEM_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.OnceOnlyHints — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.ProjectionDecalComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getElementBonusDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getMapName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSeasonSelectedName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSheetSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getSheetVehPartName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION.getShortBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VEHICLE_CUSTOMIZATION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_bottom_panel — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:51Z | runtime_introspection | Read-only REPL inventory: 619 symbols and 606 relationships.
