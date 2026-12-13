# holiday_ops.gui.impl.lobby.marketplace runtime API

- Module: holiday_ops.gui.impl.lobby.marketplace
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:07Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.marketplace

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "CollectionName", 
    "CustomizationModes", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_INDICES", 
    "ICustomizationService", 
    "IItemsCache", 
    "MarketplaceConsts", 
    "StyledMode", 
    "_COLLECTIONS_UI_IDS_MAP", 
    "_getItemTypeID", 
    "absolute_import", 
    "adisp_process", 
    "awaitNextFrame", 
    "bonusChecker", 
    "createBonuses", 
    "dependency", 
    "getHOMarketplaceRewardBonuses", 
    "getKitName", 
    "getMarketItemBonusesFromItem", 
    "getMarketRewards", 
    "getNonQuestBonuses", 
    "marketPlaceKeySortOrder", 
    "showStyleFromMarketPlace", 
    "viewitems"
  ]
}

### holiday_ops.gui.impl.lobby.marketplace.CollectionName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ASIAN", 
    "ATM", 
    "BRO", 
    "CAT", 
    "CHRISTMAS", 
    "DOG", 
    "FAIRYTALE", 
    "GIFT2", 
    "GIFTSYSTEM", 
    "MEGA", 
    "MODERNWESTERN", 
    "NEWYEAR", 
    "ORIENTAL", 
    "SOVIET", 
    "SURPRISE", 
    "TRADITIONALWESTERN", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.marketplace.CustomizationModes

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

### holiday_ops.gui.impl.lobby.marketplace.GUI_ITEM_TYPE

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

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService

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

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.marketplace.IItemsCache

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

### holiday_ops.gui.impl.lobby.marketplace.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.IItemsCache"
}

### holiday_ops.gui.impl.lobby.marketplace.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.IItemsCache"
}

### holiday_ops.gui.impl.lobby.marketplace.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.IItemsCache"
}

### holiday_ops.gui.impl.lobby.marketplace.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.IItemsCache"
}

### holiday_ops.gui.impl.lobby.marketplace.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.IItemsCache"
}

### holiday_ops.gui.impl.lobby.marketplace.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.IItemsCache"
}

### holiday_ops.gui.impl.lobby.marketplace.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.IItemsCache"
}

### holiday_ops.gui.impl.lobby.marketplace.MarketplaceConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIONS", 
    "BUY_REWARDS", 
    "CATEGORY_ITEMS", 
    "CATEGORY_NAME", 
    "CHECK_PREV_HO_LEVEL", 
    "CONFIG_NAME", 
    "ITEM_ACTIONS", 
    "ITEM_ID", 
    "ITEM_PRICE", 
    "ITEM_REWARDS", 
    "REWARD_DISCOUNT", 
    "REWARD_SKIP_DUPLICATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "STYLE_SLOT", 
    "_applyItems", 
    "_cancelChanges", 
    "_fillOutfits", 
    "_getAnchorVOs", 
    "_getAppliedItems", 
    "_getRequestData", 
    "_installItem", 
    "_isOutfitsEmpty", 
    "_isOutfitsModified", 
    "_onStart", 
    "_onVehicleChangeStarted", 
    "_removeItem", 
    "_selectItem", 
    "_sellItem", 
    "_settingsCore", 
    "changeAutoRent", 
    "changeStyleProgressionLevel", 
    "clearStyle", 
    "getDependenciesData", 
    "getPurchaseItems", 
    "getStyleInfo", 
    "getStyleProgressionLevel", 
    "isAutoRentEnabled", 
    "modifiedStyle", 
    "originalStyle", 
    "prolongRent", 
    "removeStyle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
  ]
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._applyItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._cancelChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._fillOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._getAnchorVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._getAppliedItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._getRequestData

- Kind: method
- Signature: (self, purchaseItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._installItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._isOutfitsEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._isOutfitsModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._onStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._selectItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode._sellItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.changeAutoRent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.changeStyleProgressionLevel

- Kind: method
- Signature: (self, toLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.clearStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.getDependenciesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.getPurchaseItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.getStyleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.getStyleProgressionLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.isAutoRentEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.modifiedStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.originalStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.prolongRent

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace.StyledMode.removeStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.marketplace.StyledMode"
}

### holiday_ops.gui.impl.lobby.marketplace._getItemTypeID

- Kind: function
- Signature: (itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.marketplace.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.marketplace.awaitNextFrame

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.marketplace.bonusChecker

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.marketplace.createBonuses

- Kind: function
- Signature: (bonusData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.marketplace.getHOMarketplaceRewardBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.marketplace.getKitName

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.marketplace.getMarketItemBonusesFromItem

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.marketplace.getMarketRewards

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.marketplace.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.marketplace.marketPlaceKeySortOrder

- Kind: function
- Signature: (bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.marketplace.showStyleFromMarketPlace

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.marketplace.viewitems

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

- holiday_ops.gui.impl.lobby.marketplace.CollectionName — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.marketplace.CustomizationModes — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.marketplace.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.buyItems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.closeCustomization (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.createCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.destroyCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getAnchorParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCamouflages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getHightlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getItemByCD (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getItemByID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getItems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getPaints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getSelectionMode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getStyles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.highlightRegions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.isRegionSelected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.resetHighlighting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.selectRegions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.sellItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.setDOFenabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.setDOFparams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.showCustomization (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.startHighlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.stopHighlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.isOver3dScene (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.marketplace.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.marketplace.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.marketplace.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.marketplace.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.marketplace.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.marketplace.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.marketplace.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.marketplace.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.marketplace.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.marketplace.MarketplaceConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode._applyItems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode._cancelChanges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode._fillOutfits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode._getAnchorVOs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode._getAppliedItems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode._getRequestData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode._installItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode._isOutfitsEmpty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode._isOutfitsModified (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode._onStart (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode._onVehicleChangeStarted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode._removeItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode._selectItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode._sellItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode.changeAutoRent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode.changeStyleProgressionLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode.clearStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode.getDependenciesData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode.getPurchaseItems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode.getStyleInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode.getStyleProgressionLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode.isAutoRentEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode.prolongRent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_METHOD → holiday_ops.gui.impl.lobby.marketplace.StyledMode.removeStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.marketplace.StyledMode.modifiedStyle (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.marketplace.StyledMode.originalStyle (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.marketplace.StyledMode — INHERITS → gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.marketplace — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:07Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 90 relationships.
