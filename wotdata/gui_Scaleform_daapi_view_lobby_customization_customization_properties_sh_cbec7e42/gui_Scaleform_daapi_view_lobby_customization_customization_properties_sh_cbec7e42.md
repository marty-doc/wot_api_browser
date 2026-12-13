# gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet runtime API

- Module: gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:52Z
- Symbols: 344
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "Area", 
    "C11nId", 
    "CLIENT_COMMAND_SOURCES", 
    "CUSTOMIZATION_ALIASES", 
    "CustomizationCamoSwatchVO", 
    "CustomizationChamomileButtons", 
    "CustomizationModeSource", 
    "CustomizationModes", 
    "CustomizationPropertiesSheet", 
    "CustomizationPropertiesSheetMeta", 
    "CustomizationPropertySheetLogger", 
    "CustomizationTabs", 
    "CustomizationViewKeys", 
    "DialogButtons", 
    "EDITABLE_STYLE_IRREMOVABLE_TYPES", 
    "EDITING_STYLE_REASONS", 
    "FmtArgs", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IHangarSpace", 
    "IItemsCache", 
    "Options", 
    "R", 
    "RES_ICONS", 
    "SCALE_SIZE", 
    "SeasonType", 
    "VEHICLE_CUSTOMIZATION", 
    "VIEW_ALIAS", 
    "WarningDialogBuilder", 
    "WindowLayer", 
    "_APPLY_TO_OTHER_SEASONS_DIALOG", 
    "_DEFAULT_COLORNUM", 
    "_MAX_PALETTES", 
    "_MIN_PROGRESSION_LEVEL", 
    "_PALETTE_BACKGROUND", 
    "_PALETTE_HEIGHT", 
    "_PALETTE_TEXTURE", 
    "_PALETTE_WIDTH", 
    "_PROGRESSION_LEVEL_ICONS", 
    "_PROGRESSION_LEVEL_ICONS_HOVER", 
    "_SEASONS_REMOVE_TEXT", 
    "_logger", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "camoIconTemplate", 
    "dependency", 
    "dialogs", 
    "g_currentVehicle", 
    "getAncestors", 
    "getAvailableRegions", 
    "getCustomizationTankPartName", 
    "isSlotLocked", 
    "islice", 
    "logging", 
    "makeHtmlString", 
    "namedtuple", 
    "reduce", 
    "text_styles", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.Area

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new C11nId object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new C11nId object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId.areaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId.regionIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId.slotType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CLIENT_COMMAND_SOURCES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "RANGE", 
    "RENTED_STYLE_RADIAL_MENU", 
    "UNDEFINED"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CUSTOMIZATION_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "ANCHOR_STATE_LOCKED", 
    "ANCHOR_STATE_PREVIEW", 
    "ANCHOR_STATE_REMOVED", 
    "ANCHOR_STATE_SELECTED_EMPTY", 
    "ANCHOR_STATE_SELECTED_FILLED", 
    "ANCHOR_STATE_UNSELECTED_EMPTY", 
    "ANCHOR_STATE_UNSELECTED_FILLED", 
    "ANCHOR_TYPE_NORMAL", 
    "ANCHOR_TYPE_REGION", 
    "ANCHOR_TYPE_SPECIFIC", 
    "COLOR_BTNS_GROUP", 
    "CONFIRM_CUSTOMIZATION_ITEM_DIALOG", 
    "CUSTOMIZATION_SEASON", 
    "CUSTOMIZATION_SEASON_", 
    "CUSTOMIZATION_SEASON_SUMMER", 
    "CUSTOMIZATION_SHEET_ACTION_APPLY_TO_ALL_PARTS", 
    "CUSTOMIZATION_SHEET_ACTION_APPLY_TO_ALL_SEASONS", 
    "CUSTOMIZATION_SHEET_ACTION_CLOSE", 
    "CUSTOMIZATION_SHEET_ACTION_COLOR_CHANGE", 
    "CUSTOMIZATION_SHEET_ACTION_EDIT", 
    "CUSTOMIZATION_SHEET_ACTION_EDIT_STYLE", 
    "CUSTOMIZATION_SHEET_ACTION_GET_BACK", 
    "CUSTOMIZATION_SHEET_ACTION_HORIZONZONTAL_MIRROR", 
    "CUSTOMIZATION_SHEET_ACTION_INFO", 
    "CUSTOMIZATION_SHEET_ACTION_MOVE", 
    "CUSTOMIZATION_SHEET_ACTION_REMOVE_FROM_ALL_PARTS", 
    "CUSTOMIZATION_SHEET_ACTION_REMOVE_ONE", 
    "CUSTOMIZATION_SHEET_ACTION_SCALE_CHANGE", 
    "CUSTOMIZATION_SHEET_ACTION_SWITCH_PROGRESSION_LVL", 
    "CUSTOMIZATION_SHEET_ACTION_VERTICAL_MIRROR", 
    "CUSTOMIZATION_SHEET_BTN_RENDERER_UI", 
    "CUSTOMIZATION_SHEET_RENT_CHECKBOX_CHANGE", 
    "CUSTOMIZATION_SHEET_SCALE_COLOR_RENDERER_UI", 
    "CUSTOMIZATION_SHEET_SWITCH_RENDERER_UI", 
    "INNER_ENTRY_POINT", 
    "INNER_ENTRY_POINT_STATS_TRACKER_ANIM", 
    "PROGRESSION_STYLES_STAGE_SWITCHER", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROJECTION_DECAL_FORMFACTOR_ANY", 
    "PROJECTION_DECAL_FORMFACTOR_RECT1X2", 
    "PROJECTION_DECAL_FORMFACTOR_RECT1X3", 
    "PROJECTION_DECAL_FORMFACTOR_RECT1X4", 
    "PROJECTION_DECAL_FORMFACTOR_RECT1X6", 
    "PROJECTION_DECAL_FORMFACTOR_SQUARE", 
    "SCALE_BTNS_GROUP", 
    "SOUND_CUST_CHOICE_NUMBER_DENIED", 
    "SOUND_CUST_HIGHLIGHT", 
    "SOUND_CUST_LOCK", 
    "SOUND_CUST_NEGATIVE", 
    "SOUND_RADIAL_BIG", 
    "SOUND_RADIAL_SMALL", 
    "SOUND_RADIAL_UNLOCK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CustomizationCamoSwatchVO(paletteIcon, selected)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "paletteIcon", 
    "selected"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationCamoSwatchVO object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationCamoSwatchVO object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO.paletteIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO.selected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationChamomileButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL_SCALE", 
    "CLOSE", 
    "MOVE", 
    "REMOVE", 
    "ROTATE", 
    "SCALE_1X", 
    "SCALE_2X", 
    "SCALE_3X"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationModeSource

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationModes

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    "_CustomizationPropertiesSheet__applyToOtherAreas", 
    "_CustomizationPropertiesSheet__applyToOtherSeasons", 
    "_CustomizationPropertiesSheet__attachToAnchor", 
    "_CustomizationPropertiesSheet__getLockedSeasonsString", 
    "_CustomizationPropertiesSheet__installProjectionDecalToAllSeasonsDialogCallback", 
    "_CustomizationPropertiesSheet__isAncestorAppliedForOutfit", 
    "_CustomizationPropertiesSheet__isCustomMode", 
    "_CustomizationPropertiesSheet__isEditableStyle", 
    "_CustomizationPropertiesSheet__isItemAppliedToAllRegions", 
    "_CustomizationPropertiesSheet__isItemAppliedToAllSeasons", 
    "_CustomizationPropertiesSheet__makeAttachmentRenderersVOs", 
    "_CustomizationPropertiesSheet__makeAttachmentRotateRendererVO", 
    "_CustomizationPropertiesSheet__makeAttachmentScaleRendererVO", 
    "_CustomizationPropertiesSheet__makeCamoColorRendererVO", 
    "_CustomizationPropertiesSheet__makeCamouflageRenderersVOs", 
    "_CustomizationPropertiesSheet__makeCloseRendererVO", 
    "_CustomizationPropertiesSheet__makeDecalRenderersVOs", 
    "_CustomizationPropertiesSheet__makeEditInscriptionRendererVO", 
    "_CustomizationPropertiesSheet__makeEditStyleRendererVO", 
    "_CustomizationPropertiesSheet__makeGetBackRendererVO", 
    "_CustomizationPropertiesSheet__makeMirrorRendererVO", 
    "_CustomizationPropertiesSheet__makeModificationsRenderersVOs", 
    "_CustomizationPropertiesSheet__makePaintRenderersVOs", 
    "_CustomizationPropertiesSheet__makeProjectionDecalInstallToOtherSeasonsNotifyString", 
    "_CustomizationPropertiesSheet__makeProjectionDecalRenderersVOs", 
    "_CustomizationPropertiesSheet__makeRemoveRendererVO", 
    "_CustomizationPropertiesSheet__makeRenderersVOs", 
    "_CustomizationPropertiesSheet__makeRentSelectorRendererVO", 
    "_CustomizationPropertiesSheet__makeScaleRendererVO", 
    "_CustomizationPropertiesSheet__makeSetOnOtherSeasonsRendererVO", 
    "_CustomizationPropertiesSheet__makeSetOnOtherTankPartsRendererVO", 
    "_CustomizationPropertiesSheet__makeSlotVO", 
    "_CustomizationPropertiesSheet__makeStyleInfoRendererVO", 
    "_CustomizationPropertiesSheet__makeStyleRenderersVOs", 
    "_CustomizationPropertiesSheet__makeSwitchProgressionLevelRendererVO", 
    "_CustomizationPropertiesSheet__makeVO", 
    "_CustomizationPropertiesSheet__onCacheResync", 
    "_CustomizationPropertiesSheet__onComponentChanged", 
    "_CustomizationPropertiesSheet__onEditModeEnabled", 
    "_CustomizationPropertiesSheet__onItemSold", 
    "_CustomizationPropertiesSheet__onItemsBought", 
    "_CustomizationPropertiesSheet__onItemsInstalled", 
    "_CustomizationPropertiesSheet__onItemsRemoved", 
    "_CustomizationPropertiesSheet__onSlotSelected", 
    "_CustomizationPropertiesSheet__onTabChanged", 
    "_CustomizationPropertiesSheet__onUpdateSwitchers", 
    "_CustomizationPropertiesSheet__onVehicleChanged", 
    "_CustomizationPropertiesSheet__removeElement", 
    "_CustomizationPropertiesSheet__removeFromAllAreas", 
    "_CustomizationPropertiesSheet__showApplyToOtherSeasonsDialog", 
    "_CustomizationPropertiesSheet__update", 
    "_CustomizationPropertiesSheet__updateInscriptionController", 
    "_CustomizationPropertiesSheet__updateItemAppliedToAllFlag", 
    "_CustomizationPropertiesSheet__updateProgressionLevel", 
    "_currentComponent", 
    "_currentItem", 
    "_currentSlotData", 
    "_currentStyle", 
    "_dispose", 
    "_hangarSpace", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "attached", 
    "attachedAnchor", 
    "elementControlsHide", 
    "handleBuyWindow", 
    "handleDelBtn", 
    "handleEscBtn", 
    "handleLobbyClick", 
    "hide", 
    "inEditMode", 
    "itemsCache", 
    "locateOnAnchor", 
    "locateToCustomizationPreview", 
    "onActionBtnClick", 
    "onClose", 
    "registerInscriptionController", 
    "service", 
    "show", 
    "visible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CustomizationPropertiesSheetMeta.CustomizationPropertiesSheetMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__applyToOtherAreas

- Kind: method
- Signature: (self, installItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__applyToOtherSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__attachToAnchor

- Kind: method
- Signature: (self, anchor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__getLockedSeasonsString

- Kind: method
- Signature: (self, lockedSeasons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__installProjectionDecalToAllSeasonsDialogCallback

- Kind: method
- Signature: (self, confirmed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__isAncestorAppliedForOutfit

- Kind: method
- Signature: (self, season, ancestors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__isCustomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__isEditableStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__isItemAppliedToAllRegions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__isItemAppliedToAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeAttachmentRenderersVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeAttachmentRotateRendererVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeAttachmentScaleRendererVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeCamoColorRendererVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeCamouflageRenderersVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeCloseRendererVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeDecalRenderersVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeEditInscriptionRendererVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeEditStyleRendererVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeGetBackRendererVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeMirrorRendererVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeModificationsRenderersVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makePaintRenderersVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeProjectionDecalInstallToOtherSeasonsNotifyString

- Kind: method
- Signature: (self, lockedSeasons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeProjectionDecalRenderersVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeRemoveRendererVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeRenderersVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeRentSelectorRendererVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeScaleRendererVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeSetOnOtherSeasonsRendererVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeSetOnOtherTankPartsRendererVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeSlotVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeStyleInfoRendererVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeStyleRenderersVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeSwitchProgressionLevelRendererVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onCacheResync

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onComponentChanged

- Kind: method
- Signature: (self, slotId, refreshCarousel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onEditModeEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onItemSold

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onItemsBought

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onItemsInstalled

- Kind: method
- Signature: (self, item, slotId, seasonId, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onItemsRemoved

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onSlotSelected

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onTabChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onUpdateSwitchers

- Kind: method
- Signature: (self, left, right)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__removeElement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__removeFromAllAreas

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__showApplyToOtherSeasonsDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__updateInscriptionController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__updateItemAppliedToAllFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__updateProgressionLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._currentComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._currentItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._currentSlotData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._currentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.attached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.attachedAnchor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.elementControlsHide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.handleBuyWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.handleDelBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.handleEscBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.handleLobbyClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.inEditMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.locateOnAnchor

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.locateToCustomizationPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.onActionBtnClick

- Kind: method
- Signature: (self, actionType, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.registerInscriptionController

- Kind: method
- Signature: (self, inscriptionController, inputLines)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.visible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "as_hideS", 
    "as_setArrowsStatesS", 
    "as_setDataAndShowS", 
    "elementControlsHide", 
    "onActionBtnClick", 
    "onClose", 
    "registerInscriptionController"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta.as_hideS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta.as_setArrowsStatesS

- Kind: method
- Signature: (self, left, right)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta.as_setDataAndShowS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta.elementControlsHide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta.onActionBtnClick

- Kind: method
- Signature: (self, actionType, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta.registerInscriptionController

- Kind: method
- Signature: (self, inscriptionController, inputLines)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertySheetLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CustomizationPropertySheetLogger__needToLogForSlot", 
    "onChamomileClick", 
    "onScaleClick"
  ], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertySheetLogger._CustomizationPropertySheetLogger__needToLogForSlot

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertySheetLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertySheetLogger.onChamomileClick

- Kind: method
- Signature: (self, button, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertySheetLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertySheetLogger.onScaleClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertySheetLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationTabs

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationViewKeys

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.EDITING_STYLE_REASONS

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.FmtArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.gen.view_models.common.format_string_arg_model.FormatStringArgModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.Options

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COMBO_MIRRORED", 
    "MIRRORED_HORIZONTALLY", 
    "MIRRORED_VERTICALLY", 
    "NONE", 
    "PROJECTION_DECALS_ALLOWED_OPTIONS", 
    "PROJECTION_DECALS_ALLOWED_OPTIONS_VALUE", 
    "RANGE"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.SeasonType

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.SeasonType"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getBonusName

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getElementBonusDesc

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getMapName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getSeasonName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getSeasonSelectedName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText

- Kind: method
- Signature: (cls, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription

- Kind: method
- Signature: (cls, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getSheetSeasonName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getSheetVehPartName

- Kind: method
- Signature: (cls, elementType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getShortBonusName

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.WarningDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.builders.ResSimpleDialogBuilder"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet._APPLY_TO_OTHER_SEASONS_DIALOG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet._DEFAULT_COLORNUM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet._MAX_PALETTES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet._MIN_PROGRESSION_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet._PALETTE_BACKGROUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet._PALETTE_HEIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet._PALETTE_TEXTURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet._PALETTE_WIDTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet._logger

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.camoIconTemplate

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.getAncestors

- Kind: function
- Signature: (intCD, styleDependencies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.getAvailableRegions

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.getCustomizationTankPartName

- Kind: function
- Signature: (areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.isSlotLocked

- Kind: function
- Signature: (outfit, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.islice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

islice(iterable, [start,] stop [, step]) --> islice object

Return an iterator whose next() method returns selected values from an
iterable.  If start is specified, will skip all preceding elements;
otherwise, start defaults to zero.  Step defaults to one.  If
specified as another value, step determines how many values are 
skipped between successive calls.  Works like a slice() on a list
but returns an iterator.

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

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.reduce

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.wg_await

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

- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.Area — INHERITS → vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.C11nId — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CUSTOMIZATION_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO.paletteIcon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO.selected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationCamoSwatchVO — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationChamomileButtons — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationModeSource — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationModes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta.as_setArrowsStatesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta.as_setDataAndShowS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta.elementControlsHide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta.onActionBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta.registerInscriptionController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheetMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__applyToOtherAreas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__applyToOtherSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__attachToAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__getLockedSeasonsString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__installProjectionDecalToAllSeasonsDialogCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__isAncestorAppliedForOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__isCustomMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__isEditableStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__isItemAppliedToAllRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__isItemAppliedToAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeAttachmentRenderersVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeAttachmentRotateRendererVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeAttachmentScaleRendererVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeCamoColorRendererVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeCamouflageRenderersVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeCloseRendererVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeDecalRenderersVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeEditInscriptionRendererVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeEditStyleRendererVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeGetBackRendererVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeMirrorRendererVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeModificationsRenderersVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makePaintRenderersVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeProjectionDecalInstallToOtherSeasonsNotifyString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeProjectionDecalRenderersVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeRemoveRendererVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeRenderersVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeRentSelectorRendererVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeScaleRendererVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeSetOnOtherSeasonsRendererVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeSetOnOtherTankPartsRendererVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeSlotVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeStyleInfoRendererVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeStyleRenderersVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeSwitchProgressionLevelRendererVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onComponentChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onEditModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onItemSold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onItemsBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onItemsInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onItemsRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onSlotSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onTabChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onUpdateSwitchers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__removeElement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__removeFromAllAreas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__showApplyToOtherSeasonsDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__updateInscriptionController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__updateItemAppliedToAllFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._CustomizationPropertiesSheet__updateProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.elementControlsHide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.handleBuyWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.handleDelBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.handleEscBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.handleLobbyClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.locateOnAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.locateToCustomizationPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.onActionBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.registerInscriptionController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._currentComponent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._currentItem (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._currentSlotData (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet._currentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.attached (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.attachedAnchor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.inEditMode (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet.visible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertiesSheet — INHERITS → gui.Scaleform.daapi.view.meta.CustomizationPropertiesSheetMeta.CustomizationPropertiesSheetMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertySheetLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertySheetLogger._CustomizationPropertySheetLogger__needToLogForSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertySheetLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertySheetLogger.onChamomileClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertySheetLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertySheetLogger.onScaleClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationPropertySheetLogger — INHERITS → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.CustomizationViewKeys — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.EDITING_STYLE_REASONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.FmtArgs — INHERITS → gui.impl.gen.view_models.common.format_string_arg_model.FormatStringArgModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.SeasonType — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getElementBonusDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getMapName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getSeasonSelectedName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getSheetSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getSheetVehPartName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION.getShortBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VEHICLE_CUSTOMIZATION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.WarningDialogBuilder — INHERITS → gui.impl.dialogs.builders.ResSimpleDialogBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet.islice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet — IMPORTS → gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_properties_sheet — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:52Z | runtime_introspection | Read-only REPL inventory: 344 symbols and 327 relationships.
