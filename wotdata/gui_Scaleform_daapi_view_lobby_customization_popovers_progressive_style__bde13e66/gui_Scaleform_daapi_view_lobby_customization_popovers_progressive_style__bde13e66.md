# gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover runtime API

- Module: gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:30:48Z
- Symbols: 116
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "C11nId", 
    "C11nPopoverItemData", 
    "CustomizationProgressiveKitPopoverMeta", 
    "DisjunctionCarouselFilter", 
    "EDITABLE_STYLE_IRREMOVABLE_TYPES", 
    "FilterAliases", 
    "FilterTypes", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "ITEM_TYPE_TO_SLOT_TYPE", 
    "POPOVER_SEASONS_ORDER", 
    "ProgressiveStylePopover", 
    "R", 
    "REQ_CRITERIA", 
    "SEASONS_ORDER", 
    "SEASON_TYPE_TO_NAME", 
    "SeasonType", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "fitOutfit", 
    "g_currentVehicle", 
    "getCurrentVehicleAvailableRegionsMap", 
    "getItemPricesVO", 
    "getItemSlotType", 
    "makeHtmlString", 
    "orderKey", 
    "removePartsFromOutfit", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

C11nId(areaId, slotType, regionIdx)

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new C11nId object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new C11nId object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId.areaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId.regionIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId.slotType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nPopoverItemData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "isBase", 
    "isFromInventory", 
    "isRemovable", 
    "isRemoved", 
    "item", 
    "season", 
    "slotsIds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setDefaultButtonEnabledS", 
    "as_setHeaderS", 
    "as_setItemsS", 
    "as_showClearMessageS", 
    "onFilterChanged", 
    "remove", 
    "removeAll", 
    "setToDefault"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta.as_setDefaultButtonEnabledS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CustomizationProgressiveKitPopoverMeta.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta.as_setHeaderS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CustomizationProgressiveKitPopoverMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta.as_setItemsS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CustomizationProgressiveKitPopoverMeta.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta.as_showClearMessageS

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CustomizationProgressiveKitPopoverMeta.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta.onFilterChanged

- Kind: method
- Signature: (self, showHistoric, showNonHistoric, showFantastic, showProgressiveLocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "showHistoric", 
      "showNonHistoric", 
      "showFantastic", 
      "showProgressiveLocked"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CustomizationProgressiveKitPopoverMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta.remove

- Kind: method
- Signature: (self, id, itemsList, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "id", 
      "itemsList", 
      "seasonType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CustomizationProgressiveKitPopoverMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta.removeAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CustomizationProgressiveKitPopoverMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta.setToDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CustomizationProgressiveKitPopoverMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "criteria", 
    "fini", 
    "isApplied", 
    "isAvailable", 
    "isEnabled", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/customization_carousel.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/customization_carousel.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter.isApplied

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/customization_carousel.py", 
    "first_line": 1091, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter.isEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/customization_carousel.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter.update

- Kind: method
- Signature: (self, value, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/customization_carousel.py", 
    "first_line": 1105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.FilterAliases

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.FilterTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FANTASTICAL", 
    "HISTORIC", 
    "LOCKED", 
    "NON_HISTORIC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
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

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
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

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ProgressiveStylePopover__buildList", 
    "_ProgressiveStylePopover__getBaseOutfit", 
    "_ProgressiveStylePopover__getFilterReq", 
    "_ProgressiveStylePopover__getSeasonGroupVO", 
    "_ProgressiveStylePopover__getSeasonItemsData", 
    "_ProgressiveStylePopover__hasIsRemovable", 
    "_ProgressiveStylePopover__initFilters", 
    "_ProgressiveStylePopover__makeItemDataVO", 
    "_ProgressiveStylePopover__service", 
    "_ProgressiveStylePopover__setClearMessage", 
    "_ProgressiveStylePopover__setHeader", 
    "_ProgressiveStylePopover__update", 
    "_dispose", 
    "_populate", 
    "onFilterChanged", 
    "onWindowClose", 
    "remove", 
    "removeAll", 
    "setToDefault"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CustomizationProgressiveKitPopoverMeta.CustomizationProgressiveKitPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__buildList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__getBaseOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__getFilterReq

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__getSeasonGroupVO

- Kind: method
- Signature: (season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__getSeasonItemsData

- Kind: method
- Signature: (self, season, purchaseItems, availableRegionsMap, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "season", 
      "purchaseItems", 
      "availableRegionsMap", 
      "vehicleDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__hasIsRemovable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__initFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__makeItemDataVO

- Kind: method
- Signature: (self, itemData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__setClearMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__setHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover.onFilterChanged

- Kind: method
- Signature: (self, showHistoric, showNonHistoric, showFantastic, showProgressiveLocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "showHistoric", 
      "showNonHistoric", 
      "showFantastic", 
      "showProgressiveLocked"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover.remove

- Kind: method
- Signature: (self, intCD, slotIds, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "slotIds", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover.removeAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover.setToDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/progressive_style_popover.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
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

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.SeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.SeasonType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaKind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_constants.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.fitOutfit

- Kind: function
- Signature: (outfit, availableRegionsMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "outfit", 
      "availableRegionsMap"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.getCurrentVehicleAvailableRegionsMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.getItemPricesVO

- Kind: function
- Signature: (*itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/__init__.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.getItemSlotType

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.orderKey

- Kind: function
- Signature: (itemData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/__init__.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.removePartsFromOutfit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "season", 
      "outfit", 
      "intCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 1213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nId — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.C11nPopoverItemData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta.as_setDefaultButtonEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta.as_setHeaderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta.as_setItemsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta.as_showClearMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta.onFilterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta.removeAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta.setToDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.CustomizationProgressiveKitPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter.isApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter.criteria (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter.isAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.DisjunctionCarouselFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.FilterAliases — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.FilterTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__getBaseOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__getFilterReq (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__getSeasonGroupVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__getSeasonItemsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__hasIsRemovable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__initFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__makeItemDataVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__setClearMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__setHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._ProgressiveStylePopover__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover.onFilterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover.removeAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover.setToDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.ProgressiveStylePopover — INHERITS → gui.Scaleform.daapi.view.meta.CustomizationProgressiveKitPopoverMeta.CustomizationProgressiveKitPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.SeasonType — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:30:48Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 111 relationships.
