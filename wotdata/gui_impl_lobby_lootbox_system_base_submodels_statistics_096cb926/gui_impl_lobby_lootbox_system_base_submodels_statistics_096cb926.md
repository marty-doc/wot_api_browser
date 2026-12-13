# gui.impl.lobby.lootbox_system.base.submodels.statistics runtime API

- Module: gui.impl.lobby.lootbox_system.base.submodels.statistics
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:59:32Z
- Symbols: 215
- Resources: 0

## Runtime symbols

### gui.impl.lobby.lootbox_system.base.submodels.statistics

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "CREW_BOOK_RARITY", 
    "DemountKit", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ILootBoxSystemController", 
    "MentoringLicense", 
    "RecertificationForm", 
    "RewardsCategoriesModel", 
    "Statistics", 
    "TYPE_CHECKING", 
    "Type", 
    "_COMBINED", 
    "_COUNT_REWARDS", 
    "_CUSTOMIZATIONS", 
    "_GOODIES", 
    "_ITEMS", 
    "_REWARD_ORDER", 
    "_TOKENS", 
    "_UNCOUNTABLE", 
    "_count2DStyles", 
    "_count3DStyles", 
    "_countAttachments", 
    "_countBattleBonusX5", 
    "_countBlueprints", 
    "_countBountyEquipment", 
    "_countBrochures", 
    "_countConsumables", 
    "_countCrew", 
    "_countCrewBonusX3", 
    "_countCrewBooks", 
    "_countCustomizations", 
    "_countDirectives", 
    "_countExperimentalEquipment", 
    "_countGoodies", 
    "_countGuides", 
    "_countImprovedEquipment", 
    "_countItems", 
    "_countMentoringLicense", 
    "_countPersonalReserves", 
    "_countRations", 
    "_countRecertificationForm", 
    "_countStandardEquipment", 
    "_countStyles", 
    "_countTokens", 
    "_countVehicles", 
    "_isBrochure", 
    "_isCrewBook", 
    "_isDemountKit", 
    "_isDirective", 
    "_isEquipment", 
    "_isGuide", 
    "_isMentoringLicense", 
    "_isOptionalDevice", 
    "_isRecertificationForm", 
    "_logger", 
    "_makeRewardModel", 
    "dependency", 
    "logging"
  ]
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.CREW_BOOK_RARITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL_TYPES", 
    "CREW_COMMON", 
    "CREW_EPIC", 
    "CREW_RARE", 
    "NO_NATION_TYPES", 
    "ORDER", 
    "PERSONAL", 
    "UNIVERSAL", 
    "UNIVERSAL_BROCHURE", 
    "UNIVERSAL_GUIDE"
  ], 
  "bases": []
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "bigIcon", 
    "demountKitGuiType", 
    "demountKitType", 
    "description", 
    "formattedShortDescription", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getIcon", 
    "getOverlayType", 
    "getSellPrice", 
    "icon", 
    "iconInfo", 
    "intCD", 
    "inventoryCount", 
    "isForSale", 
    "itemTypeID", 
    "itemTypeName", 
    "longDescription", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.demountKitGuiType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.demountKitType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.getIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.getSellPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.iconInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.longDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.GUI_ITEM_TYPE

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

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService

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

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache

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

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache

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

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "bigIcon", 
    "description", 
    "formattedShortDescription", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getOverlayType", 
    "getSellPrice", 
    "icon", 
    "iconInfo", 
    "intCD", 
    "inventoryCount", 
    "isForSale", 
    "itemTypeID", 
    "itemTypeName", 
    "longDescription", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.getSellPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.iconInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.longDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "bigIcon", 
    "description", 
    "formattedShortDescription", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getOverlayType", 
    "getSellPrice", 
    "icon", 
    "iconInfo", 
    "intCD", 
    "inventoryCount", 
    "isForSale", 
    "itemTypeID", 
    "itemTypeName", 
    "longDescription", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.getSellPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.iconInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.longDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getCount", 
    "getType", 
    "setCount", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel.setCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "REWARD_ORDER", 
    "_Statistics__eventName", 
    "_Statistics__iterLootBoxesRewardModels", 
    "_Statistics__lootBoxes", 
    "_Statistics__updateRewards", 
    "_getRewardModel", 
    "_prepareRewardModel", 
    "reset", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics._Statistics__iterLootBoxesRewardModels

- Kind: method
- Signature: (self, rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics._Statistics__updateRewards

- Kind: method
- Signature: (self, model, rewardsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics._getRewardModel

- Kind: method
- Signature: (cls, rewardType, rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics._prepareRewardModel

- Kind: method
- Signature: (cls, rewardType, rewardsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics.update

- Kind: method
- Signature: (self, model, lootBoxID, isResetCompleted, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ATTACHMENT", 
    "BATTLEBONUSX5", 
    "BLUEPRINTS", 
    "BOUNTYEQUIPMENT", 
    "BROCHURE", 
    "COMPONENTS", 
    "CONSUMABLES", 
    "CREDITS", 
    "CREWBONUSX3", 
    "CREWBOOK", 
    "CREWMEMBER", 
    "CRYSTAL", 
    "CUSTOMIZATIONS", 
    "DIRECTIVES", 
    "EXPERIMENTALEQUIPMENT", 
    "FREEXP", 
    "GOLD", 
    "GUIDE", 
    "IMPROVEDEQUIPMENT", 
    "LOOTBOX", 
    "MENTORINGLICENSE", 
    "PERSONALRESERVES", 
    "PREMIUMPLUS", 
    "RATIONS", 
    "RECERTIFICATIONFORM", 
    "STANDARDEQUIPMENT", 
    "STYLE", 
    "STYLE3D", 
    "VEHICLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._TOKENS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.tuple"
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._count2DStyles

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._count3DStyles

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countAttachments

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countBattleBonusX5

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countBlueprints

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countBountyEquipment

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countBrochures

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countConsumables

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countCrew

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countCrewBonusX3

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countCrewBooks

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countCustomizations

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countDirectives

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countExperimentalEquipment

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countGoodies

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countGuides

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countImprovedEquipment

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countItems

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countMentoringLicense

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countPersonalReserves

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countRations

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countRecertificationForm

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countStandardEquipment

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countStyles

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countTokens

- Kind: function
- Signature: (rewardData, tokenName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._countVehicles

- Kind: function
- Signature: (rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._isBrochure

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._isCrewBook

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._isDemountKit

- Kind: function
- Signature: (goodie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._isDirective

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._isEquipment

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._isGuide

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._isMentoringLicense

- Kind: function
- Signature: (goodie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._isOptionalDevice

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._isRecertificationForm

- Kind: function
- Signature: (goodie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.statistics._logger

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

### gui.impl.lobby.lootbox_system.base.submodels.statistics._makeRewardModel

- Kind: function
- Signature: (rewardType, rewardsCount)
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

- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.formattedShortDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.getFormattedValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.getFullNameForResource (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.getIcon (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.getSellPrice (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.bigIcon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.demountKitGuiType (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.demountKitType (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.description (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.icon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.iconInfo (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.intCD (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.inventoryCount (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.isForSale (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.longDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.nationID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.shortDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit.userName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.DemountKit — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.formattedShortDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.getFormattedValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.getFullNameForResource (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.getSellPrice (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.bigIcon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.description (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.icon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.iconInfo (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.intCD (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.inventoryCount (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.isForSale (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.longDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.nationID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.shortDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense.userName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.MentoringLicense — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.formattedShortDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.getFormattedValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.getFullNameForResource (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.getSellPrice (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.bigIcon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.description (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.icon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.iconInfo (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.intCD (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.inventoryCount (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.isForSale (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.longDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.nationID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.shortDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm.userName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RecertificationForm — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel.getCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel.getType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel.setCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel.setType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.RewardsCategoriesModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics._Statistics__iterLootBoxesRewardModels (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics._Statistics__updateRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics._getRewardModel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics._prepareRewardModel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics.reset (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics.update (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.Statistics — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.submodels.statistics.Type — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.submodels.statistics — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.lootbox_system.base.submodels.statistics — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.base.submodels.statistics — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:32Z | runtime_introspection | Read-only REPL inventory: 215 symbols and 177 relationships.
