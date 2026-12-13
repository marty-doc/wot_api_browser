# gui.Scaleform.daapi.view.lobby.customization.filter_popover runtime API

- Module: gui.Scaleform.daapi.view.lobby.customization.filter_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:53Z
- Symbols: 116
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.customization.filter_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "CustomizationFilterButtons", 
    "CustomizationFilterLogger", 
    "CustomizationFiltersPopoverMeta", 
    "CustomizationTabs", 
    "CustomizationViewKeys", 
    "FilterPopover", 
    "FiltersPopoverVO", 
    "ICustomizationService", 
    "OrderedDict", 
    "PROJECTION_DECAL_TEXT_FORM_TAG", 
    "ProjectionDecalFormTags", 
    "R", 
    "Rarity", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "iteritems", 
    "logging", 
    "makeTooltip", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL_GROUPS", 
    "APPLIED", 
    "FANTASTICAL", 
    "GROUP_TEMPLATE", 
    "HISTORIC", 
    "IN_DEPOT", 
    "NON_HISTORIC", 
    "RARITY_TEMPLATE", 
    "RESET_FILTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_CustomizationFilterLogger__ctx", 
    "_CustomizationFilterLogger__needToLogFilterClick", 
    "_CustomizationFilterLogger__service", 
    "onFilterClick", 
    "onGroupFilterClick", 
    "onPrimaryFilterClick", 
    "onRarityFilterClick", 
    "onViewClose", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger._CustomizationFilterLogger__needToLogFilterClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onFilterClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onGroupFilterClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onPrimaryFilterClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onRarityFilterClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onViewClose

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onViewOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "as_enableDefBtnS", 
    "as_setDataS", 
    "changeGroup", 
    "onFilterChange", 
    "onFormChange", 
    "onRarityChange", 
    "setDefaultFilter", 
    "setHideOnAnotherVeh", 
    "setShowOnlyAcquired", 
    "setShowOnlyEditableStyles", 
    "setShowOnlyHistoric", 
    "setShowOnlyProgressionDecals"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.as_enableDefBtnS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.changeGroup

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.onFilterChange

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.onFormChange

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.onRarityChange

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setDefaultFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setHideOnAnotherVeh

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setShowOnlyAcquired

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setShowOnlyEditableStyles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setShowOnlyHistoric

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setShowOnlyProgressionDecals

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationTabs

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

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationViewKeys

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

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "PROJECTION_DECAL_IMAGE_FORM_TAG", 
    "_FilterPopover__createUpdateVO", 
    "_dispose", 
    "_populate", 
    "changeGroup", 
    "onFilterChange", 
    "onFormChange", 
    "onRarityChange", 
    "service", 
    "setDefaultFilter", 
    "setHideOnAnotherVeh", 
    "setShowOnlyAcquired", 
    "setShowOnlyApplied", 
    "setShowOnlyEditableStyles", 
    "setShowOnlyFantastical", 
    "setShowOnlyHistoric", 
    "setShowOnlyNonEditableStyles", 
    "setShowOnlyNonHistoric", 
    "setShowOnlyProgressionDecals", 
    "updateDefaultButton"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CustomizationFiltersPopoverMeta.CustomizationFiltersPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover._FilterPopover__createUpdateVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.changeGroup

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.onFilterChange

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.onFormChange

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.onRarityChange

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setDefaultFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setHideOnAnotherVeh

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyAcquired

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyApplied

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyEditableStyles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyFantastical

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyHistoric

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyNonEditableStyles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyNonHistoric

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyProgressionDecals

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.updateDefaultButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FiltersPopoverVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "additionalCheckBoxData", 
    "additionalEnabled", 
    "asDict", 
    "basicFilterType", 
    "btnDefault", 
    "btnDefaultTooltip", 
    "filterBtns", 
    "formsBtns", 
    "formsBtnsLbl", 
    "groupType", 
    "groupTypeSelectedIndex", 
    "lblAdditional", 
    "lblGroups", 
    "lblShowOnlyFilters", 
    "lblTitle", 
    "raritiesBtns", 
    "raritiesBtnsLbl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FiltersPopoverVO.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FiltersPopoverVO"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ProjectionDecalFormTags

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

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.Rarity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "FILTERABLE", 
    "LEGENDARY", 
    "RARE", 
    "UI_EFFECT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover._logger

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

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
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

- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterButtons — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger._CustomizationFilterLogger__needToLogFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onGroupFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onPrimaryFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onRarityFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onViewClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onViewOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger — INHERITS → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.as_enableDefBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.changeGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.onFilterChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.onFormChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.onRarityChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setDefaultFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setHideOnAnotherVeh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setShowOnlyAcquired (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setShowOnlyEditableStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setShowOnlyHistoric (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setShowOnlyProgressionDecals (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationViewKeys — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover._FilterPopover__createUpdateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.changeGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.onFilterChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.onFormChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.onRarityChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setDefaultFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setHideOnAnotherVeh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyAcquired (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyEditableStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyFantastical (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyHistoric (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyNonEditableStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyNonHistoric (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyProgressionDecals (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.updateDefaultButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover — INHERITS → gui.Scaleform.daapi.view.meta.CustomizationFiltersPopoverMeta.CustomizationFiltersPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FiltersPopoverVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.FiltersPopoverVO.asDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FiltersPopoverVO — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.fromkeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.iterkeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.itervalues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.keys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.move_to_end (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.pop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.popitem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.setdefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.values (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ProjectionDecalFormTags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.Rarity — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:53Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 118 relationships.
