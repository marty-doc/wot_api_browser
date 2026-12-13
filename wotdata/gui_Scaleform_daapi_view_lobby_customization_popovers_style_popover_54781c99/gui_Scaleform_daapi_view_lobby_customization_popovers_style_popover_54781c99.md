# gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover runtime API

- Module: gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:54Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "CustomizationKitPopoverMeta", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "POPOVER_SEASONS_ORDER", 
    "R", 
    "SEASONS_ORDER", 
    "SEASON_TYPE_TO_NAME", 
    "SeasonType", 
    "SortableDAAPIDataProvider", 
    "StylePopover", 
    "StylePopoverDataProvider", 
    "TYPES_ORDER", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_currentVehicle", 
    "makeHtmlString", 
    "text_styles", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "as_getDPS", 
    "as_setAutoProlongationCheckboxEnabledS", 
    "as_setAutoProlongationCheckboxSelectedS", 
    "as_setHeaderS", 
    "as_showClearMessageS", 
    "removeCustomizationKit", 
    "updateAutoProlongation"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta.as_getDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta.as_setAutoProlongationCheckboxEnabledS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta.as_setAutoProlongationCheckboxSelectedS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta.as_setHeaderS

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta.as_showClearMessageS

- Kind: method
- Signature: (self, isClear, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta.removeCustomizationKit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta.updateAutoProlongation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SeasonType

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

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SeasonType"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getSelectedIdxHandler", 
    "pyGetSelectedIdx", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "pySortOn", 
    "sortOnHandler", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider.getSelectedIdxHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider.pyRequestItemAt

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider.pyRequestItemRange

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider.pySortOn

- Kind: method
- Signature: (self, fields, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider.sortOnHandler

- Kind: method
- Signature: (self, fieldName, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider.sortedCollection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_StylePopover__service", 
    "_StylePopover__setClearMessage", 
    "_StylePopover__setHeader", 
    "_StylePopover__setRent", 
    "_StylePopover__update", 
    "_dispose", 
    "_populate", 
    "onWindowClose", 
    "removeCustomizationKit", 
    "updateAutoProlongation"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CustomizationKitPopoverMeta.CustomizationKitPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover._StylePopover__setClearMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover._StylePopover__setHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover._StylePopover__setRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover._StylePopover__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover.removeCustomizationKit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover.updateAutoProlongation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_StylePopoverDataProvider__getModifiedOutfit", 
    "_StylePopoverDataProvider__getSeasonItemsData", 
    "_StylePopoverDataProvider__makeItemDataVO", 
    "_StylePopoverDataProvider__orderKey", 
    "_StylePopoverDataProvider__service", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "rebuildList"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider._StylePopoverDataProvider__getModifiedOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider._StylePopoverDataProvider__getSeasonItemsData

- Kind: method
- Signature: (self, style, season, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider._StylePopoverDataProvider__makeItemDataVO

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider._StylePopoverDataProvider__orderKey

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider.buildList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider.rebuildList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.makeHtmlString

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

- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta.as_setAutoProlongationCheckboxEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta.as_setAutoProlongationCheckboxSelectedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta.as_setHeaderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta.as_showClearMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta.removeCustomizationKit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta.updateAutoProlongation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.CustomizationKitPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SeasonType — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.SortableDAAPIDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider._StylePopoverDataProvider__getModifiedOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider._StylePopoverDataProvider__getSeasonItemsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider._StylePopoverDataProvider__makeItemDataVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider._StylePopoverDataProvider__orderKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopoverDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover._StylePopover__setClearMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover._StylePopover__setHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover._StylePopover__setRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover._StylePopover__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover.removeCustomizationKit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover.updateAutoProlongation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover.StylePopover — INHERITS → gui.Scaleform.daapi.view.meta.CustomizationKitPopoverMeta.CustomizationKitPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:54Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 95 relationships.
