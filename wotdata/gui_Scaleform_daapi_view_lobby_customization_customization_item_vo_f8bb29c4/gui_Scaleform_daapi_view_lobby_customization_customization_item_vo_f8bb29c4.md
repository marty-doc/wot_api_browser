# gui.Scaleform.daapi.view.lobby.customization.customization_item_vo runtime API

- Module: gui.Scaleform.daapi.view.lobby.customization.customization_item_vo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:52Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "AccountSettings", 
    "CUSTOMIZATION_STYLE_ITEMS_VISITED", 
    "CustomizationCarouselRendererVO", 
    "EDITING_STYLE_REASONS", 
    "EditingStyleReason", 
    "GUI_ITEM_TYPE", 
    "ITEM_PRICE_EMPTY", 
    "PROJECTION_DECAL_FORM_TO_UI_ID", 
    "PROJECTION_DECAL_IMAGE_FORM_TAG", 
    "ProjectionDecalFormTags", 
    "R", 
    "VEHICLE_CUSTOMIZATION", 
    "_DEFAULT_IMAGE_SCALE", 
    "_ICON_ALPHA_BY_GUI_ITEM_TYPE", 
    "_PROJECTION_DECAL_FORM_TO_IMAGE_SCALE", 
    "absolute_import", 
    "backport", 
    "buildCustomizationItemDataVO", 
    "getItemPricesVO", 
    "isRendererPipelineDeferred", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.CUSTOMIZATION_STYLE_ITEMS_VISITED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.CustomizationCarouselRendererVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "asDict", 
    "autoRentEnabled", 
    "buyOperationAllowed", 
    "buyPrice", 
    "customizationDisplayType", 
    "defaultIconAlpha", 
    "editBtnEnabled", 
    "editNoveltyCounter", 
    "editableIcon", 
    "extraNames", 
    "formFactor", 
    "formIconSource", 
    "hasBonus", 
    "icon", 
    "imageCached", 
    "imageScale", 
    "intCD", 
    "isAllSeasons", 
    "isAlreadyUsed", 
    "isChained", 
    "isDarked", 
    "isDim", 
    "isEquipped", 
    "isInProgress", 
    "isLinked", 
    "isNew", 
    "isProgressionRewindEnabled", 
    "isRare", 
    "isRental", 
    "isSpecial", 
    "isUnsuitable", 
    "isWide", 
    "isWithSerialNumber", 
    "lockText", 
    "locked", 
    "noveltyCounter", 
    "progressionLevel", 
    "quantity", 
    "rarityBackgroundIconSource", 
    "rarityIconSource", 
    "rentalInfoText", 
    "showAlert", 
    "showDetailItems", 
    "showDisabled", 
    "showEditBtnHint", 
    "showEditableHint", 
    "showRareIcon", 
    "tooltip", 
    "typeId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.CustomizationCarouselRendererVO.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.CustomizationCarouselRendererVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.EDITING_STYLE_REASONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "IS_EDITABLE", 
    "NOT_EDITABLE", 
    "NOT_HAVE_ANY_PROGRESSIVE_DECALS", 
    "NOT_REACHED_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.EditingStyleReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.ProjectionDecalFormTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "PREFIX", 
    "RECT1X2", 
    "RECT1X3", 
    "RECT1X4", 
    "RECT1X6", 
    "SQUARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION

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

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getBonusName

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getElementBonusDesc

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getMapName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSeasonName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSeasonSelectedName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText

- Kind: method
- Signature: (cls, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription

- Kind: method
- Signature: (cls, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSheetSeasonName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSheetVehPartName

- Kind: method
- Signature: (cls, elementType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getShortBonusName

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo._DEFAULT_IMAGE_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.buildCustomizationItemDataVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.getItemPricesVO

- Kind: function
- Signature: (*itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.isRendererPipelineDeferred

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

- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.CustomizationCarouselRendererVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.CustomizationCarouselRendererVO.asDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.CustomizationCarouselRendererVO — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.EDITING_STYLE_REASONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.EditingStyleReason — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.ProjectionDecalFormTags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getElementBonusDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getMapName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSeasonSelectedName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSheetSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSheetVehPartName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getShortBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:52Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 75 relationships.
