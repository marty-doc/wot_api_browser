# comp7.gui.impl.lobby.tooltips.style3d_tooltip runtime API

- Module: comp7.gui.impl.lobby.tooltips.style3d_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:08Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.tooltips.style3d_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "R", 
    "Style3dTooltip", 
    "Style3dTooltipModel", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "getSuitableText"
  ]
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.GUI_ITEM_TYPE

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

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService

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

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_Style3dTooltip__c11nService", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip._onLoading

- Kind: method
- Signature: (self, styleId, vehiclesStr, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getStyleId", 
    "getVehicles", 
    "setStyleId", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel.getStyleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel.setStyleId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel.setVehicles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.style3d_tooltip.getSuitableText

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

- comp7.gui.impl.lobby.tooltips.style3d_tooltip.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.buyItems (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.closeCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.createCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.destroyCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCamouflages (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getHightlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getItemByCD (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getItemByID (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getPaints (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getSelectionMode (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getStyles (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.highlightRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.init (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.isRegionSelected (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.resetHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.selectRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.sellItem (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.setDOFenabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.setDOFparams (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.showCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.startHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.stopHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.isOver3dScene (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel.getStyleId (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel.getVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel.setStyleId (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel.setVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.Style3dTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.style3d_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:08Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 85 relationships.
