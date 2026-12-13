# web.web_client_api.ui.vehicle runtime API

- Module: web.web_client_api.ui.vehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:25Z
- Symbols: 433
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.vehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 120, 
  "attribute_names": [
    "AccountSettings", 
    "ClientSelectableCameraObject", 
    "CompensationSpec", 
    "CompensationType", 
    "Currency", 
    "CustomizationModes", 
    "CustomizationNamesToTypes", 
    "DEFAULT_STYLED_VEHICLES", 
    "Field", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IEpicBattleMetaGameController", 
    "IItemsCache", 
    "ITEM_TYPES", 
    "IVehicleComparisonBasket", 
    "ItemPackEntry", 
    "ItemPackType", 
    "ItemPackTypeGroup", 
    "LOG_ERROR", 
    "MONEY_UNDEFINED", 
    "Money", 
    "NotificationPriorityLevel", 
    "ObtainingMethods", 
    "OptionalBlocks", 
    "R", 
    "REQUIRED_COMPENSATION_FIELDS", 
    "REQUIRED_CUSTOMCREW_FIELDS", 
    "REQUIRED_ITEM_FIELDS", 
    "REQUIRED_TANKMAN_FIELDS", 
    "REQ_CRITERIA", 
    "STYLE_PREVIEW_VEHICLES_POOL", 
    "SoftException", 
    "SystemMessages", 
    "TabID", 
    "VEHICLE_PREVIEW", 
    "VEHPREVIEW_CONSTANTS", 
    "VIEW_ALIAS", 
    "VehicleCompareWebApiMixin", 
    "VehicleComparisonBasketWebApiMixin", 
    "VehicleOfferEntry", 
    "VehiclePreviewWebApiMixin", 
    "VehicleSellWebApiMixin", 
    "W2CSchema", 
    "_BPBitStylePreviewSchema", 
    "_CUSTOM_CREW_KEYS", 
    "_ItemPackEntry", 
    "_ItemPackValidationError", 
    "_MarathonRewardScreen", 
    "_MarathonVehiclePackPreviewSchema", 
    "_ShowcaseVehicleStylePreviewSchema", 
    "_VehicleCustomizationPreviewSchema", 
    "_VehicleListStylePreviewSchema", 
    "_VehicleMarathonStylePreviewSchema", 
    "_VehicleOfferEntry", 
    "_VehicleOffersPreviewSchema", 
    "_VehiclePackPreviewSchema", 
    "_VehiclePreviewSchema", 
    "_VehicleSchema", 
    "_VehicleStylePreviewSchema", 
    "_VehicleStylePreviewWithTabsSchema", 
    "_buyPriceValidator", 
    "_doesVehicleCDExist", 
    "_equalsCompensations", 
    "_getItemKey", 
    "_getOfferCrew", 
    "_getOfferID", 
    "_getOfferStr", 
    "_getRentLeft", 
    "_getStylePreviewShowFunc", 
    "_isValidObtainingMethod", 
    "_logger", 
    "_ms", 
    "_parseBuyPrice", 
    "_parseItemsPack", 
    "_parseOffers", 
    "_parseRent", 
    "_pushInvalidPreviewMessage", 
    "_validateBlocks", 
    "_validateItemsCompensation", 
    "_validateItemsCompensationRequiredFields", 
    "_validateItemsCustomCrewRequiredFields", 
    "_validateItemsPack", 
    "_validateItemsPackTypes", 
    "_validateItemsRequiredFields", 
    "_validatePrice", 
    "_validateVehiclesCDList", 
    "absolute_import", 
    "backport", 
    "basestring", 
    "canInstallStyle", 
    "dependency", 
    "event_dispatcher", 
    "first", 
    "g_currentVehicle", 
    "getCDFromId", 
    "getCurrentLocalServerTimestamp", 
    "getDateTimeInLocal", 
    "getDateTimeInUTC", 
    "getLogger", 
    "getTimeStructInLocal", 
    "getTimestampFromISO", 
    "groupby", 
    "partial", 
    "random", 
    "showHangar", 
    "showMarathonRewardScreen", 
    "showMissionsMarathon", 
    "showStyleBuyingPreview", 
    "showStylePreview", 
    "showStyleProgressionPreview", 
    "utcToLocalDatetime", 
    "vehicles", 
    "viewitems", 
    "w2c"
  ]
}

### web.web_client_api.ui.vehicle.AccountSettings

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

### web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.deselectAll

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onDeselect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.switchCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

### web.web_client_api.ui.vehicle.CompensationSpec

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CompensationSpec(type, value, count)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "type", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### web.web_client_api.ui.vehicle.CompensationSpec._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.CompensationSpec"
}

### web.web_client_api.ui.vehicle.CompensationSpec._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CompensationSpec object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.CompensationSpec"
}

### web.web_client_api.ui.vehicle.CompensationSpec._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CompensationSpec object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.CompensationSpec"
}

### web.web_client_api.ui.vehicle.CompensationSpec.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.CompensationSpec"
}

### web.web_client_api.ui.vehicle.CompensationSpec.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.CompensationSpec"
}

### web.web_client_api.ui.vehicle.CompensationSpec.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.CompensationSpec"
}

### web.web_client_api.ui.vehicle.CompensationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MONEY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.ui.vehicle.Currency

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

### web.web_client_api.ui.vehicle.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Currency"
}

### web.web_client_api.ui.vehicle.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Currency"
}

### web.web_client_api.ui.vehicle.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Currency"
}

### web.web_client_api.ui.vehicle.CustomizationModes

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

### web.web_client_api.ui.vehicle.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.vehicle.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Field"
}

### web.web_client_api.ui.vehicle.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Field"
}

### web.web_client_api.ui.vehicle.GUI_ITEM_TYPE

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

### web.web_client_api.ui.vehicle.ICustomizationService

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

### web.web_client_api.ui.vehicle.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

### web.web_client_api.ui.vehicle.IItemsCache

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

### web.web_client_api.ui.vehicle.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.IItemsCache"
}

### web.web_client_api.ui.vehicle.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IItemsCache"
}

### web.web_client_api.ui.vehicle.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IItemsCache"
}

### web.web_client_api.ui.vehicle.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.IItemsCache"
}

### web.web_client_api.ui.vehicle.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IItemsCache"
}

### web.web_client_api.ui.vehicle.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IItemsCache"
}

### web.web_client_api.ui.vehicle.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.IItemsCache"
}

### web.web_client_api.ui.vehicle.ITEM_TYPES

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

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

### web.web_client_api.ui.vehicle.ItemPackEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ItemPackEntry(type, id, count, groupID, compensation, iconSource, title, description, extra)

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compensation", 
    "count", 
    "description", 
    "extra", 
    "groupID", 
    "iconSource", 
    "id", 
    "title", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### web.web_client_api.ui.vehicle.ItemPackEntry._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ItemPackEntry"
}

### web.web_client_api.ui.vehicle.ItemPackEntry._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ItemPackEntry object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ItemPackEntry"
}

### web.web_client_api.ui.vehicle.ItemPackEntry._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ItemPackEntry object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.ItemPackEntry"
}

### web.web_client_api.ui.vehicle.ItemPackEntry.compensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.ItemPackEntry"
}

### web.web_client_api.ui.vehicle.ItemPackEntry.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.ItemPackEntry"
}

### web.web_client_api.ui.vehicle.ItemPackEntry.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.ItemPackEntry"
}

### web.web_client_api.ui.vehicle.ItemPackEntry.extra

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.ItemPackEntry"
}

### web.web_client_api.ui.vehicle.ItemPackEntry.groupID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.ItemPackEntry"
}

### web.web_client_api.ui.vehicle.ItemPackEntry.iconSource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.ItemPackEntry"
}

### web.web_client_api.ui.vehicle.ItemPackEntry.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.ItemPackEntry"
}

### web.web_client_api.ui.vehicle.ItemPackEntry.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.ItemPackEntry"
}

### web.web_client_api.ui.vehicle.ItemPackEntry.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.ItemPackEntry"
}

### web.web_client_api.ui.vehicle.ItemPackType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 92, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ATTACHMENT", 
    "BADGE", 
    "BLUEPRINT", 
    "BLUEPRINT_ANY", 
    "BLUEPRINT_INTELEGENCE_DATA", 
    "BLUEPRINT_NATIONAL", 
    "BLUEPRINT_NATIONAL_ANY", 
    "BLUEPRINT_NATIONAL_RANDOM", 
    "CAMOUFLAGE_ALL", 
    "CAMOUFLAGE_DESERT", 
    "CAMOUFLAGE_SUMMER", 
    "CAMOUFLAGE_WINTER", 
    "CREW_100", 
    "CREW_50", 
    "CREW_75", 
    "CREW_BOOK", 
    "CREW_BOOK_BROCHURE", 
    "CREW_BOOK_BROCHURE_RANDOM", 
    "CREW_BOOK_CREW_BOOK", 
    "CREW_BOOK_GUIDE", 
    "CREW_BOOK_GUIDE_RANDOM", 
    "CREW_BOOK_MANUAL_RANDOM", 
    "CREW_BOOK_PERSONAL_BOOK", 
    "CREW_BOOK_RANDOM", 
    "CREW_BOOK_UNIVERSAL_BOOK", 
    "CREW_BOOK_UNIVERSAL_BROCHURE", 
    "CREW_BOOK_UNIVERSAL_GUIDE", 
    "CREW_BUNDLE", 
    "CREW_CUSTOM", 
    "CUSTOM_BATTLE_PASS_POINTS", 
    "CUSTOM_BPCOIN", 
    "CUSTOM_CREDITS", 
    "CUSTOM_CREW_100", 
    "CUSTOM_CRYSTAL", 
    "CUSTOM_EQUIP_COIN", 
    "CUSTOM_EQUIP_COIN_EXTERNAL", 
    "CUSTOM_EVENT_COIN", 
    "CUSTOM_EVENT_COIN_EXTERNAL", 
    "CUSTOM_FREE_XP", 
    "CUSTOM_GOLD", 
    "CUSTOM_PREMIUM", 
    "CUSTOM_PREMIUM_PLUS", 
    "CUSTOM_REFERRAL_CREW", 
    "CUSTOM_SEVERAL_SLOTS", 
    "CUSTOM_SLOT", 
    "CUSTOM_SUPPLY_POINT", 
    "CUSTOM_X3_CREW_BONUS", 
    "CUSTOM_X5_BATTLE_BONUS", 
    "DECAL_1", 
    "DECAL_2", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KITS", 
    "FRONTLINE_TOKEN", 
    "GOODIE_CREDITS", 
    "GOODIE_CREW_EXPERIENCE", 
    "GOODIE_EXPERIENCE", 
    "GOODIE_FREE_AND_CREW_EXPERIENCE", 
    "GOODIE_FREE_EXPERIENCE", 
    "GOODIE_FRONTLINE_EXPERIENCE", 
    "GOODIE_GOLD", 
    "GOODIE_RECERTIFICATIONFORM", 
    "ITEM_CREW_SKIN", 
    "ITEM_DEVICE", 
    "ITEM_EQUIPMENT", 
    "ITEM_SHELL", 
    "MODIFICATION", 
    "OFFER", 
    "OFFER_BATTLE_BOOSTER", 
    "OFFER_BROCHURE", 
    "PAINT_ALL", 
    "PAINT_DESERT", 
    "PAINT_SUMMER", 
    "PAINT_WINTER", 
    "PERSONAL_NUMBER", 
    "PLAYER_BADGE", 
    "PROJECTION_DECAL", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "SINGLE_ACHIEVEMENTS", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN_INFO", 
    "VEHICLE", 
    "VEHICLE_AT_SPG", 
    "VEHICLE_HEAVY", 
    "VEHICLE_LIGHT", 
    "VEHICLE_MEDIUM", 
    "VEHICLE_SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.ui.vehicle.ItemPackTypeGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DECAL", 
    "DISCOUNT", 
    "GOODIE", 
    "ITEM", 
    "MODIFICATION", 
    "OFFER", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.ui.vehicle.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.Money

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

### web.web_client_api.ui.vehicle.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.Money"
}

### web.web_client_api.ui.vehicle.NotificationPriorityLevel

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

### web.web_client_api.ui.vehicle.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.NotificationPriorityLevel"
}

### web.web_client_api.ui.vehicle.ObtainingMethods

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BUY", 
    "OBTAIN_FOR_COINS", 
    "OBTAIN_FOR_FREE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum"
  ]
}

### web.web_client_api.ui.vehicle.OptionalBlocks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "BUYING_PANEL", 
    "CLOSE_BUTTON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.ui.vehicle.REQ_CRITERIA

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

### web.web_client_api.ui.vehicle.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

### web.web_client_api.ui.vehicle.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

### web.web_client_api.ui.vehicle.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

### web.web_client_api.ui.vehicle.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

### web.web_client_api.ui.vehicle.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

### web.web_client_api.ui.vehicle.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

### web.web_client_api.ui.vehicle.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

### web.web_client_api.ui.vehicle.STYLE_PREVIEW_VEHICLES_POOL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### web.web_client_api.ui.vehicle.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### web.web_client_api.ui.vehicle.TabID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BASE_VEHICLE", 
    "NONE", 
    "PERSONAL_NUMBER_VEHICLE", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### web.web_client_api.ui.vehicle.VEHICLE_PREVIEW

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 143, 
  "attribute_names": [
    "BUYINGPANEL_ALERTLABEL", 
    "BUYINGPANEL_AVAILABLEFORWOTPLUS", 
    "BUYINGPANEL_BUYBTN_LABEL_BUY", 
    "BUYINGPANEL_BUYBTN_LABEL_BUYITEMPACK", 
    "BUYINGPANEL_BUYBTN_LABEL_EXCHANGE", 
    "BUYINGPANEL_BUYBTN_LABEL_FORCOINSOBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_FREEOBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_OBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_OFFSPRING", 
    "BUYINGPANEL_BUYBTN_LABEL_RENT", 
    "BUYINGPANEL_BUYBTN_LABEL_RESEARCH", 
    "BUYINGPANEL_BUYBTN_LABEL_RESTORE", 
    "BUYINGPANEL_BUYBTN_LABEL_TOBOXES", 
    "BUYINGPANEL_COLLECTIBLE_NOTRESEARCHEDVEHICLESWARNING", 
    "BUYINGPANEL_COMPENSATION", 
    "BUYINGPANEL_COMPENSATION_BODY", 
    "BUYINGPANEL_CUSTOMOFFER_BUY", 
    "BUYINGPANEL_CUSTOMOFFER_RESEARCH", 
    "BUYINGPANEL_FROMBOXES_FULLLABEL", 
    "BUYINGPANEL_FROMBOXES_HIGHLIGHTENLABEL", 
    "BUYINGPANEL_FROMBOXES_LABEL", 
    "BUYINGPANEL_FRONTLINEPACK_COUPONLABEL", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_ACTIVE", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_INACTIVE", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_INACTIVE_ADD_DISCOUNT", 
    "BUYINGPANEL_LABEL", 
    "BUYINGPANEL_NOTRESEARCHEDVEHICLEWARNING", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_BODY_CREDITS", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_BODY_GOLD", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_HEADER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER_BODY", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER_HEADER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BODY_CYCLESLEFT", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BODY_TIMELEFT", 
    "BUYINGPANEL_OFFER_RENT_LABEL_CYCLE", 
    "BUYINGPANEL_OFFER_RENT_LABEL_CYCLES", 
    "BUYINGPANEL_OFFER_RENT_LABEL_ENUM", 
    "BUYINGPANEL_OFFER_RENT_LABEL_SEASON", 
    "BUYINGPANEL_OFFER_RENT_NAME_CYCLE", 
    "BUYINGPANEL_OFFER_RENT_NAME_CYCLES", 
    "BUYINGPANEL_OFFER_RENT_NAME_ENUM", 
    "BUYINGPANEL_OFFER_RENT_NAME_SEASON", 
    "BUYINGPANEL_OFFER_RENT_TITLE_FRONTLINE_ORDINAL", 
    "BUYINGPANEL_PERSONALTRADEIN_TITLE", 
    "BUYINGPANEL_PRESENT", 
    "BUYINGPANEL_PROGRESSIONSTYLES_CURRENTLEVEL", 
    "BUYINGPANEL_PROGRESSIONSTYLES_NOTIFICATION_REWIND_ENABLE_TEXT", 
    "BUYINGPANEL_PROGRESSIONSTYLES_NOTIFICATION_TEXT", 
    "BUYINGPANEL_STYLE_BUTTON_BUY", 
    "BUYINGPANEL_STYLE_CAPTION_USERMONEY", 
    "BUYINGPANEL_STYLE_DESCRIPTION_MAXLEVEL", 
    "BUYINGPANEL_STYLE_DESCRIPTION_NONPROGRESSION", 
    "BUYINGPANEL_STYLE_DESCRIPTION_WAITING", 
    "BUYINGPANEL_STYLE_STATUS_1", 
    "BUYINGPANEL_STYLE_STATUS_2", 
    "BUYINGPANEL_TRADEINLABEL", 
    "BUYINGPANEL_TRADEIN_EXPIRED", 
    "BUYINGPANEL_TRADEIN_FOOTERNOTE", 
    "BUYINGPANEL_TRADEIN_INVALIDTRADEOFFVEHICLE", 
    "BUYINGPANEL_TRADEIN_NOTAVAILABLETRADEOFFVEHICLES", 
    "BUYINGPANEL_TRADEIN_PERSONALTRADEOFFPRICETEXT", 
    "BUYINGPANEL_TRADEIN_TRADEOFFPRICEFREETEXT", 
    "BUYINGPANEL_TRADEIN_TRADEOFFPRICETEXT", 
    "BUYINGPANEL_UNIQUEVEHICLELABEL", 
    "DISCLAIMER", 
    "DISCLAIMER_BUTTON", 
    "HEADER_BACKBTN_DESCRLABEL_BATTLEMATTERS", 
    "HEADER_BACKBTN_DESCRLABEL_BATTLEMATTERSMAINREWARD", 
    "HEADER_BACKBTN_DESCRLABEL_BLUEPRINTSEXCHANGE", 
    "HEADER_BACKBTN_DESCRLABEL_CLANSUPPLY", 
    "HEADER_BACKBTN_DESCRLABEL_COLLECTIONS", 
    "HEADER_BACKBTN_DESCRLABEL_ENUM", 
    "HEADER_BACKBTN_DESCRLABEL_EVENTPROGRESSION", 
    "HEADER_BACKBTN_DESCRLABEL_FRONTLINE", 
    "HEADER_BACKBTN_DESCRLABEL_HANGAR", 
    "HEADER_BACKBTN_DESCRLABEL_LUNAR_MARATHON", 
    "HEADER_BACKBTN_DESCRLABEL_LUNAR_MARATHON_POST", 
    "HEADER_BACKBTN_DESCRLABEL_MARATHON", 
    "HEADER_BACKBTN_DESCRLABEL_PERSONALAWARDS", 
    "HEADER_BACKBTN_DESCRLABEL_RANKED", 
    "HEADER_BACKBTN_DESCRLABEL_REFERRALPROGRAM", 
    "HEADER_BACKBTN_DESCRLABEL_RESEARCHTREE", 
    "HEADER_BACKBTN_DESCRLABEL_RESOURCEWELL", 
    "HEADER_BACKBTN_DESCRLABEL_SHOP", 
    "HEADER_BACKBTN_DESCRLABEL_SKILLTREEPRESTIGE", 
    "HEADER_BACKBTN_DESCRLABEL_STORAGE", 
    "HEADER_BACKBTN_DESCRLABEL_VEHICLECOMPARE", 
    "HEADER_BACKBTN_LABEL", 
    "HEADER_CLOSEBTN_LABEL", 
    "HEADER_TITLE", 
    "HERO_HEADER_TITLE", 
    "INFOPANEL_COLLECTIBLE_DESC", 
    "INFOPANEL_COLLECTIBLE_TITLE", 
    "INFOPANEL_LEVEL", 
    "INFOPANEL_PREMIUM_BONSTEXT", 
    "INFOPANEL_PREMIUM_BONSTITLE", 
    "INFOPANEL_PREMIUM_BUILTINEQUPMENTTEXT", 
    "INFOPANEL_PREMIUM_BUILTINEQUPMENTTITLE", 
    "INFOPANEL_PREMIUM_CREDITSMULTIPLIER", 
    "INFOPANEL_PREMIUM_CREDITSTEXT", 
    "INFOPANEL_PREMIUM_CREWTRANSFERTEXT", 
    "INFOPANEL_PREMIUM_CREWTRANSFERTITLE", 
    "INFOPANEL_PREMIUM_FREEEXPMULTIPLIER", 
    "INFOPANEL_PREMIUM_FREEEXPTEXT", 
    "INFOPANEL_PREMIUM_NOCREWTRANSFERPENALTYTEXT", 
    "INFOPANEL_PREMIUM_RESERVETEXT", 
    "INFOPANEL_PREMIUM_RESERVETITLE", 
    "INFOPANEL_TAB_BROWSE_NAME", 
    "INFOPANEL_TAB_CREWINFO_LOCKTITLE", 
    "INFOPANEL_TAB_CREWINFO_NAME", 
    "INFOPANEL_TAB_ELITEFACTSHEET_INFO", 
    "INFOPANEL_TAB_ELITEFACTSHEET_TITLE", 
    "INFOPANEL_TAB_FACTSHEET_NAME", 
    "INFOPANEL_TAB_LISTDESC_CREW", 
    "INFOPANEL_TAB_LISTDESC_CREWEQUIPS", 
    "INFOPANEL_TAB_LISTDESC_CREWSKILLS", 
    "INFOPANEL_TAB_LISTDESC_CREWSKILLSEQUIPS", 
    "INFOPANEL_TAB_MODULES_NAME", 
    "INFOPANEL_TAB_MODULES_UNLOCKABLEMODULES", 
    "MODULESPANEL_LABEL", 
    "MODULESPANEL_NOMODULESOPTIONS", 
    "MODULESPANEL_STATUS_TEXT", 
    "MODULESPANEL_TITLE", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_LABEL_BUY", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_NOTENOUGHFUNDS", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_SERVICEUNAVAILABLE", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_UNAVAILABLE", 
    "SHOWCASESTYLEBUYING_BOUGHTMSG", 
    "SHOWCASESTYLEBUYING_NOVEHICLEMSG", 
    "SHOWCASESTYLEBUYING_OUTOFTIMEMSG", 
    "SHOWCASESTYLEBUYING_TIMEREMAINING_DESC", 
    "TOPPANEL_TAB_BASEVEHICLE_VEHICLE", 
    "TOPPANEL_TAB_PERSONALNUMBERVEHICLE_STYLE", 
    "TOPPANEL_TAB_STYLE", 
    "TOPPANEL_TAB_VEHICLE", 
    "getBackBtnLabel", 
    "getOfferLabel", 
    "getOfferName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.vehicle.VEHICLE_PREVIEW.getBackBtnLabel

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VEHICLE_PREVIEW"
}

### web.web_client_api.ui.vehicle.VEHICLE_PREVIEW.getOfferLabel

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VEHICLE_PREVIEW"
}

### web.web_client_api.ui.vehicle.VEHICLE_PREVIEW.getOfferName

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VEHICLE_PREVIEW"
}

### web.web_client_api.ui.vehicle.VEHPREVIEW_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.vehicle.VIEW_ALIAS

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

### web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addVehicleToCompare", 
    "comparisonBasket", 
    "getVehicleComparisonBasket"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin.addVehicleToCompare

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin.getVehicleComparisonBasket

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "openVehicleComparisonBasket"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin.openVehicleComparisonBasket

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehicleOfferEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleOfferEntry(id, eventType, rent, crew, name, label, left, buyPrice, bestOffer, buyParams, preferred)

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bestOffer", 
    "buyParams", 
    "buyPrice", 
    "crew", 
    "eventType", 
    "id", 
    "label", 
    "left", 
    "name", 
    "preferred", 
    "rent"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### web.web_client_api.ui.vehicle.VehicleOfferEntry._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

### web.web_client_api.ui.vehicle.VehicleOfferEntry._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleOfferEntry object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

### web.web_client_api.ui.vehicle.VehicleOfferEntry._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleOfferEntry object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

### web.web_client_api.ui.vehicle.VehicleOfferEntry.bestOffer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

### web.web_client_api.ui.vehicle.VehicleOfferEntry.buyParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

### web.web_client_api.ui.vehicle.VehicleOfferEntry.buyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

### web.web_client_api.ui.vehicle.VehicleOfferEntry.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

### web.web_client_api.ui.vehicle.VehicleOfferEntry.eventType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

### web.web_client_api.ui.vehicle.VehicleOfferEntry.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

### web.web_client_api.ui.vehicle.VehicleOfferEntry.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

### web.web_client_api.ui.vehicle.VehicleOfferEntry.left

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

### web.web_client_api.ui.vehicle.VehicleOfferEntry.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

### web.web_client_api.ui.vehicle.VehicleOfferEntry.preferred

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

### web.web_client_api.ui.vehicle.VehicleOfferEntry.rent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_VehiclePreviewWebApiMixin__c11n", 
    "_VehiclePreviewWebApiMixin__getLocalEndTime", 
    "_VehiclePreviewWebApiMixin__getStyledVehicleCD", 
    "_VehiclePreviewWebApiMixin__getVehiclesForStylePreview", 
    "_VehiclePreviewWebApiMixin__getVehiclesIDs", 
    "_VehiclePreviewWebApiMixin__itemsCache", 
    "_VehiclePreviewWebApiMixin__setBackUrl", 
    "_VehiclePreviewWebApiMixin__showStylePreview", 
    "_VehiclePreviewWebApiMixin__validVehiclePreview", 
    "_VehiclePreviewWebApiMixin__validVehiclePreviewPack", 
    "_getVehiclePreviewReturnAlias", 
    "_getVehiclePreviewReturnCallback", 
    "_getVehicleStylePreviewCallback", 
    "_openVehicleStylePreview", 
    "openBPBitStylePreview", 
    "openMarathonRewardScreen", 
    "openMarathonVehiclePackPreview", 
    "openMarathonVehicleStylePreview", 
    "openShowcaseVehicleStylePreview", 
    "openVehicleCustomizationPreview", 
    "openVehicleListStylePreview", 
    "openVehicleOffersPreview", 
    "openVehiclePackPreview", 
    "openVehiclePreview", 
    "openVehicleStylePreview", 
    "openVehicleStylePreviewWithTabs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__getLocalEndTime

- Kind: method
- Signature: (date)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__getStyledVehicleCD

- Kind: method
- Signature: (self, styleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__getVehiclesForStylePreview

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__getVehiclesIDs

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__setBackUrl

- Kind: method
- Signature: (cmd, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__showStylePreview

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__validVehiclePreview

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__validVehiclePreviewPack

- Kind: method
- Signature: (self, vehiclesID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._getVehiclePreviewReturnAlias

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._getVehiclePreviewReturnCallback

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._getVehicleStylePreviewCallback

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._openVehicleStylePreview

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openBPBitStylePreview

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openMarathonRewardScreen

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openMarathonVehiclePackPreview

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openMarathonVehicleStylePreview

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openShowcaseVehicleStylePreview

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleCustomizationPreview

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleListStylePreview

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleOffersPreview

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehiclePackPreview

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehiclePreview

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleStylePreview

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleStylePreviewWithTabs

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

### web.web_client_api.ui.vehicle.VehicleSellWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "itemsCache", 
    "vehicleSellDialog"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.vehicle.VehicleSellWebApiMixin.vehicleSellDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle.VehicleSellWebApiMixin"
}

### web.web_client_api.ui.vehicle.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.ui.vehicle._BPBitStylePreviewSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "alternate_item", 
    "back_btn_descr", 
    "back_url", 
    "buy_params", 
    "level", 
    "price", 
    "style_id", 
    "vehicle_cd"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.vehicle._ItemPackEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "replace"
  ], 
  "bases": [
    "web.web_client_api.common.ItemPackEntry"
  ]
}

### web.web_client_api.ui.vehicle._ItemPackEntry.replace

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle._ItemPackEntry"
}

### web.web_client_api.ui.vehicle._ItemPackValidationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### web.web_client_api.ui.vehicle._MarathonRewardScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "marathon_prefix"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.vehicle._MarathonVehiclePackPreviewSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "items", 
    "marathon_prefix", 
    "title"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.vehicle._ShowcaseVehicleStylePreviewSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "alternate_item", 
    "back_btn_descr", 
    "back_url", 
    "buy_params", 
    "discount_percent", 
    "end_date", 
    "level", 
    "obtaining_method", 
    "original_price", 
    "price", 
    "style_id", 
    "vehicle_cd"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.vehicle._VehicleCustomizationPreviewSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "style_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.vehicle._VehicleListStylePreviewSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "back_btn_descr", 
    "back_url", 
    "buy_params", 
    "level", 
    "price", 
    "style_id", 
    "vehicle_list", 
    "vehicle_min_level"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.vehicle._VehicleMarathonStylePreviewSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "back_btn_descr", 
    "back_url", 
    "marathon_prefix", 
    "style_id", 
    "vehicle_cd"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.vehicle._VehicleOfferEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "replace"
  ], 
  "bases": [
    "web.web_client_api.common.VehicleOfferEntry"
  ]
}

### web.web_client_api.ui.vehicle._VehicleOfferEntry.replace

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.vehicle._VehicleOfferEntry"
}

### web.web_client_api.ui.vehicle._VehicleOffersPreviewSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "back_url", 
    "buy_params", 
    "offers", 
    "vehicle_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.vehicle._VehiclePackPreviewSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "back_url", 
    "buy_params", 
    "buy_price", 
    "end_date", 
    "items", 
    "obtaining_method", 
    "title"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.vehicle._VehiclePreviewSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "back_url", 
    "hidden_blocks", 
    "items", 
    "vehicle_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.vehicle._VehicleSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "vehicle_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.vehicle._VehicleStylePreviewSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "alternate_item", 
    "back_btn_descr", 
    "back_url", 
    "buy_params", 
    "level", 
    "price", 
    "style_id", 
    "vehicle_cd"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.vehicle._VehicleStylePreviewWithTabsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "back_btn_descr", 
    "back_url", 
    "items", 
    "style_id", 
    "vehicle_cd"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.vehicle._buyPriceValidator

- Kind: function
- Signature: (value, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._doesVehicleCDExist

- Kind: function
- Signature: (vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._equalsCompensations

- Kind: function
- Signature: (itemA, itemB)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._getItemKey

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._getOfferCrew

- Kind: function
- Signature: (offer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._getOfferID

- Kind: function
- Signature: (offer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._getOfferStr

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._getRentLeft

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._getStylePreviewShowFunc

- Kind: function
- Signature: (styleInfo, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._isValidObtainingMethod

- Kind: function
- Signature: (obtainingMethod, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._logger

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

### web.web_client_api.ui.vehicle._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._parseBuyPrice

- Kind: function
- Signature: (buyPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._parseItemsPack

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._parseOffers

- Kind: function
- Signature: (offers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._parseRent

- Kind: function
- Signature: (offer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._pushInvalidPreviewMessage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._validateBlocks

- Kind: function
- Signature: (hiddenBlocks, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._validateItemsCompensation

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._validateItemsCompensationRequiredFields

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._validateItemsCustomCrewRequiredFields

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._validateItemsPack

- Kind: function
- Signature: (items, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._validateItemsPackTypes

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._validateItemsRequiredFields

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._validatePrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle._validateVehiclesCDList

- Kind: function
- Signature: (vehiclesCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.vehicle.canInstallStyle

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.g_currentVehicle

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

### web.web_client_api.ui.vehicle.getCDFromId

- Kind: function
- Signature: (itemType, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.getCurrentLocalServerTimestamp

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.getDateTimeInLocal

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.getDateTimeInUTC

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.getLogger

- Kind: function
- Signature: (name=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.getTimeStructInLocal

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.getTimestampFromISO

- Kind: function
- Signature: (timeISO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.groupby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

groupby(iterable[, keyfunc]) -> create an iterator which returns
(key, sub-iterator) grouped by each value of key(value).


Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.vehicle.partial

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

### web.web_client_api.ui.vehicle.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.showMarathonRewardScreen

- Kind: function
- Signature: (marathonPrefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.showMissionsMarathon

- Kind: function
- Signature: (marathonPrefix=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.showStyleBuyingPreview

- Kind: function
- Signature: (vehCD, style, descr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.showStylePreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.showStyleProgressionPreview

- Kind: function
- Signature: (vehCD, style, descr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.utcToLocalDatetime

- Kind: function
- Signature: (dateTimeInUTC)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.vehicle.w2c

- Kind: function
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

- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings._getValue (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings._readSection (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings._readUserSection (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings._setValue (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.clearCache (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.clearVersionedRules (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.completeVersionedRules (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.convert (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getBattleHints (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getCounters (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getFavorites (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getFilter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getFilterDefault (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getFilterDefaults (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getManualData (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getNewbieHints (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getNotificationDefault (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getNotifications (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getSessionSettings (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getSettings (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getSettingsDefault (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getUIFlag (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.isCleanPC (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.rebindKey (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.setBattleHints (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.setCounters (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.setFavorites (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.setFilter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.setManualData (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.setNewbieHints (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.setNotifications (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.setSessionSettings (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.setSettings (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.setUIFlag (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — DECLARES_METHOD → web.web_client_api.ui.vehicle.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject — DECLARES_METHOD → web.web_client_api.ui.vehicle.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject — DECLARES_METHOD → web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject — DECLARES_METHOD → web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject — DECLARES_METHOD → web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject — DECLARES_METHOD → web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject — DECLARES_METHOD → web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject — DECLARES_METHOD → web.web_client_api.ui.vehicle.ClientSelectableCameraObject.setState (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject — DECLARES_METHOD → web.web_client_api.ui.vehicle.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.ClientSelectableCameraObject.state (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- web.web_client_api.ui.vehicle.CompensationSpec — DECLARES_METHOD → web.web_client_api.ui.vehicle.CompensationSpec._asdict (Runtime class dictionary)
- web.web_client_api.ui.vehicle.CompensationSpec — DECLARES_METHOD → web.web_client_api.ui.vehicle.CompensationSpec._make (Runtime class dictionary)
- web.web_client_api.ui.vehicle.CompensationSpec — DECLARES_METHOD → web.web_client_api.ui.vehicle.CompensationSpec._replace (Runtime class dictionary)
- web.web_client_api.ui.vehicle.CompensationSpec — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.CompensationSpec.count (Runtime property descriptor)
- web.web_client_api.ui.vehicle.CompensationSpec — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.CompensationSpec.type (Runtime property descriptor)
- web.web_client_api.ui.vehicle.CompensationSpec — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.CompensationSpec.value (Runtime property descriptor)
- web.web_client_api.ui.vehicle.CompensationSpec — INHERITS → __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.ui.vehicle.CompensationType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ui.vehicle.Currency — DECLARES_METHOD → web.web_client_api.ui.vehicle.Currency.convertExternal (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Currency — DECLARES_METHOD → web.web_client_api.ui.vehicle.Currency.currencyExternalName (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Currency — DECLARES_METHOD → web.web_client_api.ui.vehicle.Currency.currencyInternalName (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ui.vehicle.CustomizationModes — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.Field — DECLARES_METHOD → web.web_client_api.ui.vehicle.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Field — DECLARES_METHOD → web.web_client_api.ui.vehicle.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.buyItems (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.closeCustomization (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.createCtx (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.destroyCtx (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.fini (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getAnchorParams (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getCamouflages (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getCtx (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getHightlighter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getItemByCD (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getItemByID (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getItems (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getPaints (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getSelectionMode (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getStyles (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.highlightRegions (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.init (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.isRegionSelected (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.resetHighlighting (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.selectRegions (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.sellItem (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.setDOFenabled (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.setDOFparams (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.showCustomization (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.startHighlighter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.stopHighlighter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_METHOD → web.web_client_api.ui.vehicle.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.ICustomizationService.isOver3dScene (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ICustomizationService — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- web.web_client_api.ui.vehicle.IItemsCache — DECLARES_METHOD → web.web_client_api.ui.vehicle.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IItemsCache — DECLARES_METHOD → web.web_client_api.ui.vehicle.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IItemsCache — DECLARES_METHOD → web.web_client_api.ui.vehicle.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IItemsCache — DECLARES_METHOD → web.web_client_api.ui.vehicle.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IItemsCache — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.ui.vehicle.IItemsCache — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.ui.vehicle.IItemsCache — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.ui.vehicle.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.ui.vehicle.ItemPackEntry — DECLARES_METHOD → web.web_client_api.ui.vehicle.ItemPackEntry._asdict (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ItemPackEntry — DECLARES_METHOD → web.web_client_api.ui.vehicle.ItemPackEntry._make (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ItemPackEntry — DECLARES_METHOD → web.web_client_api.ui.vehicle.ItemPackEntry._replace (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.ItemPackEntry.compensation (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.ItemPackEntry.count (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.ItemPackEntry.description (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.ItemPackEntry.extra (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.ItemPackEntry.groupID (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.ItemPackEntry.iconSource (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.ItemPackEntry.id (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.ItemPackEntry.title (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.ItemPackEntry.type (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry — INHERITS → __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.ui.vehicle.ItemPackTypeGroup — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ui.vehicle.ItemPackType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money._Money__convert (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money._copy (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money._setValue (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.apply (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.copy (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.exchange (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.extractMoneyDict (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.get (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.getCurrency (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.getNegative (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.getPositive (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.getSetCurrencies (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.getShortage (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.getSignValue (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.hasMoney (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.isCompound (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.isCurrencyDefined (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.isDefined (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.isSet (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.items (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.iterallitems (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.iteritems (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.makeFrom (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.makeFromMoneyTuple (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.makeMoney (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.replace (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.replaceAll (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.toAbs (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.toDict (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.toDictsList (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.toMoneyTuple (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.toNonNegative (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_METHOD → web.web_client_api.ui.vehicle.Money.toSignDict (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.Money.bpcoin (Runtime property descriptor)
- web.web_client_api.ui.vehicle.Money — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.Money.credits (Runtime property descriptor)
- web.web_client_api.ui.vehicle.Money — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.Money.crystal (Runtime property descriptor)
- web.web_client_api.ui.vehicle.Money — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.Money.currencies (Runtime property descriptor)
- web.web_client_api.ui.vehicle.Money — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.Money.equipCoin (Runtime property descriptor)
- web.web_client_api.ui.vehicle.Money — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.Money.eventCoin (Runtime property descriptor)
- web.web_client_api.ui.vehicle.Money — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.Money.gold (Runtime property descriptor)
- web.web_client_api.ui.vehicle.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.NotificationPriorityLevel — DECLARES_METHOD → web.web_client_api.ui.vehicle.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- web.web_client_api.ui.vehicle.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.ObtainingMethods — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum (Runtime class __bases__)
- web.web_client_api.ui.vehicle.OptionalBlocks — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ui.vehicle.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.ui.vehicle.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.ui.vehicle.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.ui.vehicle.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.ui.vehicle.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.ui.vehicle.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.ui.vehicle.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.ui.vehicle.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- web.web_client_api.ui.vehicle.TabID — INHERITS → enum.IntEnum (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VEHICLE_PREVIEW — DECLARES_METHOD → web.web_client_api.ui.vehicle.VEHICLE_PREVIEW.getBackBtnLabel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VEHICLE_PREVIEW — DECLARES_METHOD → web.web_client_api.ui.vehicle.VEHICLE_PREVIEW.getOfferLabel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VEHICLE_PREVIEW — DECLARES_METHOD → web.web_client_api.ui.vehicle.VEHICLE_PREVIEW.getOfferName (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VEHICLE_PREVIEW — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VEHPREVIEW_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin.addVehicleToCompare (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin.getVehicleComparisonBasket (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin.openVehicleComparisonBasket (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VehicleOfferEntry — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehicleOfferEntry._asdict (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehicleOfferEntry — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehicleOfferEntry._make (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehicleOfferEntry — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehicleOfferEntry._replace (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.VehicleOfferEntry.bestOffer (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.VehicleOfferEntry.buyParams (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.VehicleOfferEntry.buyPrice (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.VehicleOfferEntry.crew (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.VehicleOfferEntry.eventType (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.VehicleOfferEntry.id (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.VehicleOfferEntry.label (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.VehicleOfferEntry.left (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.VehicleOfferEntry.name (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.VehicleOfferEntry.preferred (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.ui.vehicle.VehicleOfferEntry.rent (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry — INHERITS → __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__getLocalEndTime (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__getStyledVehicleCD (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__getVehiclesForStylePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__getVehiclesIDs (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__setBackUrl (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__showStylePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__validVehiclePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__validVehiclePreviewPack (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._getVehiclePreviewReturnAlias (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._getVehiclePreviewReturnCallback (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._getVehicleStylePreviewCallback (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._openVehicleStylePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openBPBitStylePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openMarathonRewardScreen (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openMarathonVehiclePackPreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openMarathonVehicleStylePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openShowcaseVehicleStylePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleCustomizationPreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleListStylePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleOffersPreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehiclePackPreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehiclePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleStylePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleStylePreviewWithTabs (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VehicleSellWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.vehicle.VehicleSellWebApiMixin.vehicleSellDialog (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehicleSellWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.vehicle._BPBitStylePreviewSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle._ItemPackEntry — DECLARES_METHOD → web.web_client_api.ui.vehicle._ItemPackEntry.replace (Runtime class dictionary)
- web.web_client_api.ui.vehicle._ItemPackEntry — INHERITS → web.web_client_api.common.ItemPackEntry (Runtime class __bases__)
- web.web_client_api.ui.vehicle._ItemPackValidationError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.ui.vehicle._MarathonRewardScreen — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle._MarathonVehiclePackPreviewSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle._ShowcaseVehicleStylePreviewSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle._VehicleCustomizationPreviewSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle._VehicleListStylePreviewSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle._VehicleMarathonStylePreviewSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle._VehicleOfferEntry — DECLARES_METHOD → web.web_client_api.ui.vehicle._VehicleOfferEntry.replace (Runtime class dictionary)
- web.web_client_api.ui.vehicle._VehicleOfferEntry — INHERITS → web.web_client_api.common.VehicleOfferEntry (Runtime class __bases__)
- web.web_client_api.ui.vehicle._VehicleOffersPreviewSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle._VehiclePackPreviewSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle._VehiclePreviewSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle._VehicleSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle._VehicleStylePreviewSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle._VehicleStylePreviewWithTabsSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.groupby — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- web.web_client_api.ui.vehicle — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- web.web_client_api.ui.vehicle — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- web.web_client_api.ui.vehicle — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- web.web_client_api.ui.vehicle — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- web.web_client_api.ui.vehicle — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- web.web_client_api.ui.vehicle — IMPORTS → helpers.dependency (Runtime module namespace reference)
- web.web_client_api.ui.vehicle — IMPORTS → items.vehicles (Runtime module namespace reference)
- web.web_client_api.ui.vehicle — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:25Z | runtime_introspection | Read-only REPL inventory: 433 symbols and 394 relationships.
