# gui.Scaleform.daapi.view.lobby.storage.customization.customization_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.storage.customization.customization_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:50Z
- Symbols: 158
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "ConfirmC11nSellMeta", 
    "DialogsInterface", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "LEVELS_RANGE", 
    "R", 
    "REQ_CRITERIA", 
    "StorageCategoryCustomizationView", 
    "StorageCategoryCustomizationViewMeta", 
    "TOOLTIPS", 
    "_CUSTOMIZATION_ITEM_TYPES", 
    "_CustomizationFilterBit", 
    "_TABS_SORT_ORDER", 
    "_TYPE_BIT_TO_CUSTOMIZATION_TYPE_MAP", 
    "_TYPE_FILTER_ITEMS", 
    "_VehiclesFilter", 
    "_getCustomizationCriteria", 
    "_ms", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "createStorageDefVO", 
    "customizationPreview", 
    "dependency", 
    "event_dispatcher", 
    "getAvailableForSellCustomizationCount", 
    "getItemPricesVO", 
    "getSuitableText", 
    "isC11nEnabled", 
    "isCustomizationAvailableForSell", 
    "makeTooltip", 
    "math", 
    "nations", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONTEXT_MENU_HANDLER_TYPE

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

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getActionVO", 
    "getActualPrices", 
    "getDefaultPrices", 
    "getDefaultValue", 
    "getEventType", 
    "getMaxAvailableItemsCount", 
    "getStepFactor", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.confirm_customization_item_dialog_meta.ConfirmC11nBuyMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta.getActionVO

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta.getActualPrices

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta.getDefaultPrices

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta.getDefaultValue

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta.getMaxAvailableItemsCount

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta.getStepFactor

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta.submit

- Kind: method
- Signature: (self, item, count, _, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_StorageCategoryCustomizationView__sellItem", 
    "_calcItemsCount", 
    "_getClientSectionKey", 
    "_getFilteredCriteria", 
    "_getInvVehicleCriteria", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "_getRequestCriteria", 
    "_getSuitableText", 
    "_getVO", 
    "_getVoList", 
    "_getVoListForItem", 
    "_service", 
    "filterItems", 
    "navigateToCustomization", 
    "previewItem", 
    "scrolledToBottom", 
    "sellCustomizationItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StorageCategoryCustomizationViewMeta.StorageCategoryCustomizationViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._StorageCategoryCustomizationView__sellItem

- Kind: method
- Signature: (self, itemCD, count, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._calcItemsCount

- Kind: method
- Signature: (self, itemList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getClientSectionKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getFilteredCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getInvVehicleCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getItemSortKey

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getItemTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getRequestCriteria

- Kind: method
- Signature: (self, invVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getSuitableText

- Kind: method
- Signature: (self, item, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getVoList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getVoListForItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView.navigateToCustomization

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView.previewItem

- Kind: method
- Signature: (self, itemCD, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView.scrolledToBottom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView.sellCustomizationItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "navigateToCustomization", 
    "previewItem", 
    "sellCustomizationItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationViewMeta.navigateToCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationViewMeta.previewItem

- Kind: method
- Signature: (self, itemCD, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationViewMeta.sellCustomizationItem

- Kind: method
- Signature: (self, itemCD, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS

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

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view._CustomizationFilterBit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "EMBLEM", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "STAT_TRACKER", 
    "STYLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view._VehiclesFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getVehicles", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view._VehiclesFilter.getVehicles

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_view._VehiclesFilter"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view._getCustomizationCriteria

- Kind: function
- Signature: (invVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.createStorageDefVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.customizationPreview

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.getAvailableForSellCustomizationCount

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.getItemPricesVO

- Kind: function
- Signature: (*itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.getSuitableText

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.isC11nEnabled

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.isCustomizationAvailableForSell

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.viewvalues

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

- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.CONTEXT_MENU_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta.getActionVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta.getActualPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta.getDefaultPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta.getMaxAvailableItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta.getStepFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ConfirmC11nSellMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.confirm_customization_item_dialog_meta.ConfirmC11nBuyMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationViewMeta.navigateToCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationViewMeta.previewItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationViewMeta.sellCustomizationItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._StorageCategoryCustomizationView__sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._calcItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getClientSectionKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getFilteredCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getInvVehicleCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getItemSortKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getRequestCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getSuitableText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getVoList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView._getVoListForItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView.navigateToCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView.previewItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView.scrolledToBottom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView.sellCustomizationItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.StorageCategoryCustomizationView — INHERITS → gui.Scaleform.daapi.view.meta.StorageCategoryCustomizationViewMeta.StorageCategoryCustomizationViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view._CustomizationFilterBit — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view._VehiclesFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_view._VehiclesFilter.getVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view._VehiclesFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view — IMPORTS → math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view — IMPORTS → nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:50Z | runtime_introspection | Read-only REPL inventory: 158 symbols and 151 relationships.
