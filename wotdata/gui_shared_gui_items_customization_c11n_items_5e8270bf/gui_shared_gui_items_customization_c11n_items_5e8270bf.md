# gui.shared.gui_items.customization.c11n_items runtime API

- Module: gui.shared.gui_items.customization.c11n_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:59Z
- Symbols: 676
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.customization.c11n_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 104, 
  "attribute_names": [
    "Area", 
    "Attachment", 
    "Camouflage", 
    "ConcealmentBonus", 
    "Customization", 
    "CustomizationType", 
    "Decal", 
    "EDITABLE_STYLE_APPLY_TO_ALL_AREAS_TYPES", 
    "EDITING_STYLE_REASONS", 
    "EditingStyleReason", 
    "Emblem", 
    "FittingItem", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "ICustomizationService", 
    "IEventsCache", 
    "IItemsCache", 
    "ITEM_PRICE_EMPTY", 
    "ImageOptions", 
    "Inscription", 
    "Insignia", 
    "ItemPrice", 
    "ItemTags", 
    "Math", 
    "Modification", 
    "Money", 
    "Outfit", 
    "Paint", 
    "PersonalNumber", 
    "ProjectionDecal", 
    "ProjectionDecalFormTags", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "RentalInfoProvider", 
    "ResMgr", 
    "STYLE_GROUP_ID_TO_GROUP_NAME_MAP", 
    "SeasonType", 
    "Sequence", 
    "SpecialEvents", 
    "StatTracker", 
    "StatTrackerStatistic", 
    "Style", 
    "UNBOUND_VEH_KEY", 
    "VEHICLE_CUSTOMIZATION", 
    "VehicleDescr", 
    "_CAMO_ICON_TEMPLATE", 
    "_CAMO_ICON_URL", 
    "_CAMO_SWATCH_BACKGROUND", 
    "_CAMO_SWATCH_HEIGHT", 
    "_CAMO_SWATCH_WIDTH", 
    "_PERSONAL_NUM_ICON_TEMPLATE", 
    "_PERSONAL_NUM_ICON_URL", 
    "_PN_SWATCH_HEIGHT", 
    "_PN_SWATCH_WIDTH", 
    "_PREVIEW_ICON_INNER_SIZE", 
    "_PREVIEW_ICON_INNER_SIZE_DEFAULT", 
    "_PREVIEW_ICON_SIZE", 
    "_PREVIEW_ICON_TEMPLATE", 
    "_PREVIEW_ICON_URL", 
    "_PROGRESSION_LEVEL_CONDITION_INDEX", 
    "_STYLE_GROUP_ID_TO_FULL_GROUP_NAME_MAP", 
    "_STYLE_GROUP_ID_TO_GROUP_NAME_MAP", 
    "_TEXTURES_PATH", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "camoIconTemplate", 
    "camoIconUrl", 
    "cc", 
    "cmp", 
    "createNationalEmblemComponents", 
    "deepcopy", 
    "dependency", 
    "directionByTag", 
    "emptyComponent", 
    "first", 
    "g_currentVehicle", 
    "getAvailableRegions", 
    "getGroupFullNameResourceID", 
    "getImageResourceFromPath", 
    "getStatTrackersVehicleStats", 
    "getStyleGroupNameResourceID", 
    "getTextureLinkByID", 
    "getTexturePath", 
    "isEditedStyle", 
    "iteritems", 
    "lfilter", 
    "listvalues", 
    "logging", 
    "makeIntCompactDescrByID", 
    "os", 
    "parseCompDescr", 
    "parseOutfitDescr", 
    "personalNumIconTemplate", 
    "personalNumIconUrl", 
    "previewTemplate", 
    "previewUrl", 
    "range", 
    "typing", 
    "urlencode", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Area

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "MISC", 
    "TANK_PARTS"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartIndexes"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Attachment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "applyType", 
    "attachmentLogic", 
    "crashModelName", 
    "getIconApplied", 
    "hangarModelName", 
    "hasSlot", 
    "leftModelName", 
    "mayInstall", 
    "modelName", 
    "previewTexture", 
    "rightModelName", 
    "rotatable", 
    "scalable", 
    "scaleFactorId", 
    "sequenceId", 
    "size", 
    "texture"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Attachment.applyType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment"
}

### gui.shared.gui_items.customization.c11n_items.Attachment.attachmentLogic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment"
}

### gui.shared.gui_items.customization.c11n_items.Attachment.crashModelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment"
}

### gui.shared.gui_items.customization.c11n_items.Attachment.getIconApplied

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Attachment.hangarModelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment"
}

### gui.shared.gui_items.customization.c11n_items.Attachment.hasSlot

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Attachment.leftModelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment"
}

### gui.shared.gui_items.customization.c11n_items.Attachment.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Attachment.modelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment"
}

### gui.shared.gui_items.customization.c11n_items.Attachment.previewTexture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment"
}

### gui.shared.gui_items.customization.c11n_items.Attachment.rightModelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment"
}

### gui.shared.gui_items.customization.c11n_items.Attachment.rotatable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment"
}

### gui.shared.gui_items.customization.c11n_items.Attachment.scalable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment"
}

### gui.shared.gui_items.customization.c11n_items.Attachment.scaleFactorId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment"
}

### gui.shared.gui_items.customization.c11n_items.Attachment.sequenceId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment"
}

### gui.shared.gui_items.customization.c11n_items.Attachment.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment"
}

### gui.shared.gui_items.customization.c11n_items.Attachment.texture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Attachment"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getIconApplied", 
    "getSpecialArgs", 
    "icon", 
    "iconUrl", 
    "imageOptions", 
    "isFullRGB", 
    "palettes", 
    "rotation", 
    "scales", 
    "tiling", 
    "tilingSettings"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.getIconApplied

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.getSpecialArgs

- Kind: method
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.iconUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.imageOptions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.isFullRGB

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.palettes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.rotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.scales

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.tiling

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.tilingSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_camouflageId", 
    "_season", 
    "description", 
    "getFormattedValue", 
    "getValue", 
    "icon", 
    "iconBig", 
    "iconSmall", 
    "shortUserName", 
    "userName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ConcealmentBonus"
}

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.getFormattedValue

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ConcealmentBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.getValue

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ConcealmentBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ConcealmentBonus"
}

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.iconBig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ConcealmentBonus"
}

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ConcealmentBonus"
}

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ConcealmentBonus"
}

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ConcealmentBonus"
}

### gui.shared.gui_items.customization.c11n_items.Customization

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 89, 
  "attribute_names": [
    "_Customization__boundInventoryCount", 
    "_Customization__fullCount", 
    "_Customization__fullInventoryCount", 
    "_Customization__installedCount", 
    "_Customization__noveltyData", 
    "_Customization__progressingData", 
    "_Customization__questProgressInfo", 
    "_bonus", 
    "_boundVehicles", 
    "_compare", 
    "_getQuestsForToken", 
    "_installedVehicles", 
    "_matchVehicleTags", 
    "_service", 
    "availableForPurchaseProgressive", 
    "bonus", 
    "boundInventoryCount", 
    "buyCount", 
    "customizationDisplayType", 
    "eventsCache", 
    "fullCount", 
    "fullInventoryCount", 
    "getBonusIcon", 
    "getBoundVehicles", 
    "getCurrentProgressOnCurrentLevel", 
    "getCurrentProgressionDataForVehicle", 
    "getGUIEmblemID", 
    "getIconApplied", 
    "getInstalledVehicles", 
    "getLatestOpenedProgressionLevel", 
    "getMaxProgressOnCurrentLevel", 
    "getMaxProgressionLevel", 
    "getNoveltyCounter", 
    "getProgressionLevel", 
    "getQuestsProgressionInfo", 
    "getSpecialArgs", 
    "getTextureByProgressionLevel", 
    "getUnlockingQuests", 
    "getUsedProgressionLevel", 
    "groupID", 
    "groupUserName", 
    "hasBattleEffect", 
    "icon", 
    "iconByProgressionLevel", 
    "iconResourceByProgressionLevel", 
    "iconUrl", 
    "iconUrlByProgressionLevel", 
    "id", 
    "installedCount", 
    "inventoryCount", 
    "isAllSeason", 
    "isDesert", 
    "isDim", 
    "isEvent", 
    "isHiddenInUI", 
    "isLimited", 
    "isNew", 
    "isProgressionAutoBound", 
    "isProgressionRewindEnabled", 
    "isProgressive", 
    "isQuestInProgress", 
    "isQuestsProgression", 
    "isRare", 
    "isStyleOnly", 
    "isSummer", 
    "isUnlockedByToken", 
    "isUnlockingExpired", 
    "isVehicleBound", 
    "isWide", 
    "isWinter", 
    "itemFullTypeName", 
    "itemTypeName", 
    "mayApply", 
    "mayInstall", 
    "priceGroup", 
    "priceGroupTags", 
    "progressionConditions", 
    "rarity", 
    "requiredToken", 
    "season", 
    "seasons", 
    "showDisabled", 
    "specialEventIcon", 
    "specialEventName", 
    "specialEventTag", 
    "tags", 
    "texture", 
    "userType", 
    "userTypeID"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Customization._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1054, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization._getQuestsForToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization._matchVehicleTags

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.availableForPurchaseProgressive

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.bonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.boundInventoryCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.buyCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.customizationDisplayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.fullCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.fullInventoryCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getBoundVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getCurrentProgressOnCurrentLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "conditionPath"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getCurrentProgressionDataForVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getIconApplied

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getInstalledVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getLatestOpenedProgressionLevel

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 904, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getMaxProgressOnCurrentLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "conditionPath"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getMaxProgressionLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getNoveltyCounter

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getProgressionLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getQuestsProgressionInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getSpecialArgs

- Kind: method
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getTextureByProgressionLevel

- Kind: method
- Signature: (baseTexture, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "baseTexture", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 942, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getUnlockingQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.getUsedProgressionLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.groupID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.groupUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.hasBattleEffect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.iconByProgressionLevel

- Kind: method
- Signature: (self, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.iconResourceByProgressionLevel

- Kind: method
- Signature: (self, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.iconUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.iconUrlByProgressionLevel

- Kind: method
- Signature: (self, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.installedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.isAllSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.isDesert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.isDim

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.isEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.isHiddenInUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.isLimited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.isNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.isProgressionAutoBound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.isProgressionRewindEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.isProgressive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.isQuestInProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.isQuestsProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.isRare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.isStyleOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.isSummer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.isUnlockedByToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.isUnlockingExpired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.isVehicleBound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.isWinter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.itemFullTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.mayApply

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Customization.priceGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.priceGroupTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.progressionConditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.rarity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.requiredToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.season

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.seasons

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.showDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.specialEventIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.specialEventName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.specialEventTag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.texture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.Customization.userTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Customization"
}

### gui.shared.gui_items.customization.c11n_items.CustomizationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Decal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canBeMirrored"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Decal.canBeMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Decal"
}

### gui.shared.gui_items.customization.c11n_items.EDITING_STYLE_REASONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.shared.gui_items.customization.c11n_items.EditingStyleReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Emblem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Decal"
  ]
}

### gui.shared.gui_items.customization.c11n_items.FittingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 89, 
  "attribute_names": [
    "TARGETS", 
    "_MECHANICS_FACTORY", 
    "_buyPrices", 
    "_compare", 
    "_descriptor", 
    "_fullyConfigured", 
    "_getAltPrice", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_getShortInfoKey", 
    "_inventoryCount", 
    "_isBoughtForAltPrice", 
    "_isEnoughMoney", 
    "_isHidden", 
    "_isInitiallyUnlocked", 
    "_isUnlocked", 
    "_mayConsumeWalletResources", 
    "_mayPurchase", 
    "_rentInfo", 
    "_restoreInfo", 
    "_sellPrices", 
    "_sortByType", 
    "buyPrices", 
    "descriptor", 
    "fullDescription", 
    "fullyConfigured", 
    "getBigHighlightType", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBuyPrice", 
    "getConflictedEquipments", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getMechanics", 
    "getOverlayType", 
    "getParams", 
    "getRentPackage", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortInfo", 
    "getTarget", 
    "icon", 
    "iconSmall", 
    "inventoryCount", 
    "isBoughtForAltPrice", 
    "isCollectible", 
    "isForSale", 
    "isHidden", 
    "isInInventory", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInitiallyUnlocked", 
    "isInstalled", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isRemovable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isSecret", 
    "isUnlocked", 
    "level", 
    "longDescriptionSpecial", 
    "longUserName", 
    "mayInstall", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "mayRemove", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentPrice", 
    "name", 
    "rentInfo", 
    "rentLeftTime", 
    "restoreInfo", 
    "sellPrices", 
    "shortDescription", 
    "shortDescriptionSpecial", 
    "shortUserName", 
    "userName", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.customization.c11n_items.FittingItem._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 929, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "buyPrice", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem._getShortInfoKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem._isEnoughMoney

- Kind: method
- Signature: (cls, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "price", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.fullyConfigured

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getBigHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getBigOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preferred"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getConflictedEquipments

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preferred"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getShopIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.getTarget

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isBoughtForAltPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isInInventory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "setupIndex", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isInitiallyUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isRemovable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.isUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.mayObtainForMoney

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.mayObtainWithMoneyExchange

- Kind: method
- Signature: (self, money, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.mayPurchaseWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.mayRemove

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.rentInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.restoreInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.sellPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.FittingItem.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.FittingItem"
}

### gui.shared.gui_items.customization.c11n_items.GUI_ITEM_TYPE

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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService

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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService", 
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

### gui.shared.gui_items.customization.c11n_items.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

### gui.shared.gui_items.customization.c11n_items.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.shared.gui_items.customization.c11n_items.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IItemsCache"
}

### gui.shared.gui_items.customization.c11n_items.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IItemsCache"
}

### gui.shared.gui_items.customization.c11n_items.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IItemsCache"
}

### gui.shared.gui_items.customization.c11n_items.ImageOptions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FULL_RGB", 
    "NONE"
  ], 
  "bases": []
}

### gui.shared.gui_items.customization.c11n_items.Inscription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isWide"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Decal"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Inscription.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Inscription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Insignia

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "alphabet", 
    "atlas", 
    "canBeMirrored"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Insignia.alphabet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Insignia"
}

### gui.shared.gui_items.customization.c11n_items.Insignia.atlas

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Insignia"
}

### gui.shared.gui_items.customization.c11n_items.Insignia.canBeMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Insignia"
}

### gui.shared.gui_items.customization.c11n_items.ItemPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.customization.c11n_items.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ItemPrice"
}

### gui.shared.gui_items.customization.c11n_items.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ItemPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ItemPrice"
}

### gui.shared.gui_items.customization.c11n_items.ItemTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ADD_NATIONAL_EMBLEM", 
    "BATTLE_EFFECT", 
    "DIM", 
    "DISABLE_VERTICAL_MIRROR", 
    "FULL_RGB", 
    "HIDDEN_IN_UI", 
    "HIDE_IF_INCOMPATIBLE", 
    "IGR", 
    "IS_3D", 
    "LOCKED_ON_VEHICLE", 
    "NATIONAL_EMBLEM", 
    "ONLY_VERTICAL_MIRROR", 
    "PREMIUM_IGR", 
    "PROGRESSION_REQUIRED", 
    "PROGRESSION_REWIND_ENABLED", 
    "QUESTS_PROGRESSION", 
    "RARE", 
    "SHOW_DISABLED", 
    "STYLE_ONLY", 
    "STYLE_PROGRESSION", 
    "STYLE_SERIAL_NUMBER", 
    "VEHICLE_BOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Modification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "effects", 
    "isWide", 
    "modValue", 
    "useNewWear"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Modification.effects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Modification"
}

### gui.shared.gui_items.customization.c11n_items.Modification.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Modification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Modification.modValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Modification", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modType", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Modification.useNewWear

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Modification"
}

### gui.shared.gui_items.customization.c11n_items.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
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

### gui.shared.gui_items.customization.c11n_items.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "function", 
      "other"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.gui_items.customization.c11n_items.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "values", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money"
}

### gui.shared.gui_items.customization.c11n_items.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money"
}

### gui.shared.gui_items.customization.c11n_items.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money"
}

### gui.shared.gui_items.customization.c11n_items.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money"
}

### gui.shared.gui_items.customization.c11n_items.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money"
}

### gui.shared.gui_items.customization.c11n_items.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money"
}

### gui.shared.gui_items.customization.c11n_items.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "rate", 
      "default", 
      "useDiscounts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money"
}

### gui.shared.gui_items.customization.c11n_items.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "moneyTuple"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "values"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_Outfit__getTypeRegions", 
    "_Outfit__itemsCounter", 
    "_Outfit__styleProgressionLevel", 
    "_Outfit__styleSerialNumber", 
    "_construct", 
    "_containers", 
    "_id", 
    "_originalCDT", 
    "_styleDescr", 
    "_validateVehicle", 
    "_vehicleCD", 
    "adjust", 
    "chassis", 
    "clear", 
    "containers", 
    "copy", 
    "customizationDisplayType", 
    "diff", 
    "discard", 
    "getContainer", 
    "gun", 
    "has", 
    "hull", 
    "id", 
    "invalidate", 
    "invalidateItemsCounter", 
    "isEmpty", 
    "isEqual", 
    "items", 
    "itemsCounter", 
    "itemsFull", 
    "misc", 
    "modelsSet", 
    "originalCustomizationDisplayType", 
    "pack", 
    "patch", 
    "progressionLevel", 
    "removePreview", 
    "removeStyle", 
    "serialNumber", 
    "setContainer", 
    "setProgressionLevel", 
    "setSerialNumber", 
    "slots", 
    "slotsData", 
    "style", 
    "turret", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.HasStrCD"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Outfit._Outfit__getTypeRegions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleDescriptor", 
      "type", 
      "vehiclePartIds"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit._construct

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit._validateVehicle

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

### gui.shared.gui_items.customization.c11n_items.Outfit.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.containers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.customizationDisplayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.getContainer

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

### gui.shared.gui_items.customization.c11n_items.Outfit.has

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

### gui.shared.gui_items.customization.c11n_items.Outfit.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

### gui.shared.gui_items.customization.c11n_items.Outfit.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.invalidateItemsCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.isEqual

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.itemsCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

### gui.shared.gui_items.customization.c11n_items.Outfit.itemsFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.misc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

### gui.shared.gui_items.customization.c11n_items.Outfit.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

### gui.shared.gui_items.customization.c11n_items.Outfit.originalCustomizationDisplayType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

### gui.shared.gui_items.customization.c11n_items.Outfit.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.patch

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.progressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

### gui.shared.gui_items.customization.c11n_items.Outfit.removePreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.removeStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.serialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

### gui.shared.gui_items.customization.c11n_items.Outfit.setContainer

- Kind: method
- Signature: (self, areaID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "areaID", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.setProgressionLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.setSerialNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.slots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.slotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Outfit.style

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

### gui.shared.gui_items.customization.c11n_items.Outfit.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

### gui.shared.gui_items.customization.c11n_items.Outfit.vehicleCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

### gui.shared.gui_items.customization.c11n_items.Paint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "color", 
    "gloss", 
    "metallic"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Paint.color

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Paint"
}

### gui.shared.gui_items.customization.c11n_items.Paint.gloss

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Paint"
}

### gui.shared.gui_items.customization.c11n_items.Paint.metallic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Paint"
}

### gui.shared.gui_items.customization.c11n_items.PersonalNumber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "digitsCount", 
    "fontInfo", 
    "getIconApplied", 
    "isMirrored", 
    "isWide", 
    "itemFullTypeName", 
    "numberIcon", 
    "numberIconUrl", 
    "previewTexture"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.digitsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber"
}

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.fontInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber"
}

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.getIconApplied

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber"
}

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.itemFullTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber"
}

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.numberIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.numberIconUrl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.previewTexture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber"
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_ProjectionDecal__getPreviewIcon", 
    "_ProjectionDecal__getPreviewParams", 
    "_ProjectionDecal__previewIcon", 
    "_matchVehicleTags", 
    "canBeMirroredHorizontally", 
    "canBeMirroredOnlyVertically", 
    "canBeMirroredVertically", 
    "direction", 
    "formfactor", 
    "icon", 
    "iconByProgressionLevel", 
    "iconUrl", 
    "iconUrlByProgressionLevel", 
    "isWide", 
    "previewIcon", 
    "previewIconByProgressionLevel", 
    "previewIconRes", 
    "previewIconResByProgressionLevel", 
    "previewIconUrlByProgressionLevel", 
    "scaleFactorId"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Decal"
  ]
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal._ProjectionDecal__getPreviewIcon

- Kind: method
- Signature: (icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal._ProjectionDecal__getPreviewParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "level", 
      "size", 
      "innerSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal._matchVehicleTags

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal.canBeMirroredHorizontally

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal"
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal.canBeMirroredOnlyVertically

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal"
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal.canBeMirroredVertically

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal"
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal"
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal.formfactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal"
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal"
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal.iconByProgressionLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "level", 
      "size", 
      "innerSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal.iconUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal"
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal.iconUrlByProgressionLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "level", 
      "size", 
      "innerSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal.previewIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal"
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal.previewIconByProgressionLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal.previewIconRes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal"
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal.previewIconResByProgressionLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal.previewIconUrlByProgressionLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecal.scaleFactorId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ProjectionDecal"
}

### gui.shared.gui_items.customization.c11n_items.ProjectionDecalFormTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA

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

### gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA", 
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

### gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA", 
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

### gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA", 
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

### gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA", 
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

### gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA", 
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

### gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA", 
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

### gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA", 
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

### gui.shared.gui_items.customization.c11n_items.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29813, 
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

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "totalParts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "filterName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tipNum"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cardinality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "icon"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "param", 
      "method"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "branchID", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "lootBoxType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "geometryName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "masteryLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iconType", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "branchID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "id", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "conditionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "decorationId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "vehName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "type", 
      "isElite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "color_blind"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RentalInfoProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getLastFutureCycleRentInfo", 
    "_getSeasonExpiryTime", 
    "canRentRenewForSeason", 
    "getActiveSeasonRent", 
    "getExpiryState", 
    "getLastCycleRentInfo", 
    "getRentalPeriodInCycles", 
    "getTimeLeft", 
    "seasonsController"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.RentalInfoProvider"
  ]
}

### gui.shared.gui_items.customization.c11n_items.RentalInfoProvider._getLastFutureCycleRentInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RentalInfoProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RentalInfoProvider._getSeasonExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RentalInfoProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.canRentRenewForSeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RentalInfoProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.getActiveSeasonRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RentalInfoProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.getExpiryState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RentalInfoProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.getLastCycleRentInfo

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RentalInfoProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.getRentalPeriodInCycles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RentalInfoProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RentalInfoProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.SeasonType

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

### gui.shared.gui_items.customization.c11n_items.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.SeasonType", 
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

### gui.shared.gui_items.customization.c11n_items.Sequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "sequenceName"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Sequence.sequenceName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Sequence"
}

### gui.shared.gui_items.customization.c11n_items.SpecialEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FOOTBALL18", 
    "HALLOWEEN", 
    "ICONS", 
    "KURSK_BATTLE", 
    "NAMES", 
    "NY", 
    "NY18", 
    "NY19", 
    "NY20", 
    "NY21", 
    "NY22", 
    "NY23", 
    "WINTER_HUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.customization.c11n_items.StatTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getStatValue", 
    "hasSlot", 
    "trackedStatistic"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Attachment"
  ]
}

### gui.shared.gui_items.customization.c11n_items.StatTracker.getStatValue

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.StatTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.StatTracker.hasSlot

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.StatTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.StatTracker.trackedStatistic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.StatTracker"
}

### gui.shared.gui_items.customization.c11n_items.StatTrackerStatistic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALL", 
    "KILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Style

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_Style__createOutfit", 
    "_Style__dependenciesByIntCD", 
    "_Style__outfits", 
    "_Style__serialNumber", 
    "_changableTypes", 
    "_itemsCache", 
    "alternateItems", 
    "canBeEditedForVehicle", 
    "changeableSlotTypes", 
    "getAdditionalOutfit", 
    "getAlteredOutfit", 
    "getAlternateItem", 
    "getDependenciesIntCDs", 
    "getDescription", 
    "getOutfit", 
    "getRentInfo", 
    "getUpgradePrice", 
    "iconByProgressionLevel", 
    "iconUrlByProgressionLevel", 
    "is3D", 
    "isEditable", 
    "isEditedForVehicle", 
    "isInstallableOnVehicle", 
    "isItemInstallable", 
    "isLockedOnVehicle", 
    "isProgression", 
    "isProgressionPurchasable", 
    "isProgressionRequired", 
    "isProgressionRequiredCanBeEdited", 
    "isProgressive", 
    "isRentable", 
    "isRented", 
    "isWide", 
    "isWithSerialNumber", 
    "maxProgressionLevel", 
    "modelsSet", 
    "rentCount", 
    "serialNumber", 
    "userType", 
    "userTypeID"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Style._Style__createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "season", 
      "vehicleCD", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 2013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.alternateItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.Style.canBeEditedForVehicle

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.changeableSlotTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.Style.getAdditionalOutfit

- Kind: method
- Signature: (self, level, season, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "level", 
      "season", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 2005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.getAlteredOutfit

- Kind: method
- Signature: (self, itemType, itemID, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemType", 
      "itemID", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.getAlternateItem

- Kind: method
- Signature: (self, itemType, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.getDependenciesIntCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.getOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "season", 
      "vehicleCD", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.getRentInfo

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.getUpgradePrice

- Kind: method
- Signature: (self, currentLvl, targetLvl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentLvl", 
      "targetLvl"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.iconByProgressionLevel

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.iconUrlByProgressionLevel

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 2001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.is3D

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.Style.isEditable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.Style.isEditedForVehicle

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.isInstallableOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.isItemInstallable

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.isLockedOnVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.Style.isProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.Style.isProgressionPurchasable

- Kind: method
- Signature: (self, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.isProgressionRequired

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.Style.isProgressionRequiredCanBeEdited

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.isProgressive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.Style.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.Style.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.Style.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1921, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.Style.isWithSerialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.Style.maxProgressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.Style.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.Style.rentCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.Style.serialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.Style.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.Style.userTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

### gui.shared.gui_items.customization.c11n_items.UNBOUND_VEH_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11458, 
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

### gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getBonusName

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getElementBonusDesc

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getMapName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSeasonName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSeasonSelectedName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText

- Kind: method
- Signature: (cls, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription

- Kind: method
- Signature: (cls, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSheetSeasonName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSheetVehPartName

- Kind: method
- Signature: (cls, elementType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "elementType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getShortBonusName

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.VehicleDescr

- Kind: function
- Signature: (compactDescr=, typeID=, typeName=, xmlPath=, extData=, forceUpdateAttrs=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "compactDescr", 
      "typeID", 
      "typeName", 
      "xmlPath", 
      "extData", 
      "forceUpdateAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items._CAMO_ICON_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.customization.c11n_items._CAMO_ICON_URL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.customization.c11n_items._CAMO_SWATCH_BACKGROUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.customization.c11n_items._CAMO_SWATCH_HEIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.customization.c11n_items._CAMO_SWATCH_WIDTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.customization.c11n_items._PERSONAL_NUM_ICON_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.customization.c11n_items._PERSONAL_NUM_ICON_URL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.customization.c11n_items._PN_SWATCH_HEIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.customization.c11n_items._PN_SWATCH_WIDTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.customization.c11n_items._PREVIEW_ICON_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.customization.c11n_items._PREVIEW_ICON_URL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.customization.c11n_items._PROGRESSION_LEVEL_CONDITION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.customization.c11n_items._TEXTURES_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.customization.c11n_items._logger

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

### gui.shared.gui_items.customization.c11n_items.camoIconTemplate

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "texture", 
      "width", 
      "height", 
      "colors", 
      "background", 
      "options"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "gui/maps/vehicles/camouflages/camo_back.dds", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.camoIconUrl

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "texture", 
      "width", 
      "height", 
      "colors", 
      "background", 
      "options"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "gui/maps/vehicles/camouflages/camo_back.dds", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "cmp(x, y) -> integer\n\nReturn negative if x<y, zero if x==y, positive if x>y.", 
    "kind": "native_callable"
  }
}

### gui.shared.gui_items.customization.c11n_items.createNationalEmblemComponents

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "memo", 
      "_nil"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.directionByTag

- Kind: function
- Signature: (tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/__init__.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.emptyComponent

- Kind: function
- Signature: (itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.g_currentVehicle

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

### gui.shared.gui_items.customization.c11n_items.getAvailableRegions

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "areaId", 
      "slotType", 
      "vehicleDescr", 
      "vehicleOutfit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/customization/shared.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.getGroupFullNameResourceID

- Kind: function
- Signature: (groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.getImageResourceFromPath

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.getStatTrackersVehicleStats

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.customization.c11n_items.getStyleGroupNameResourceID

- Kind: function
- Signature: (groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.getTextureLinkByID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "imageID", 
      "prefix"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "img://"
    ], 
    "filename": "scripts/client/gui/shared/image_helper.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.getTexturePath

- Kind: function
- Signature: (itemTypeName, size, name, extension)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "itemTypeName", 
      "size", 
      "name", 
      "extension"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.isEditedStyle

- Kind: function
- Signature: (outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.gui_items.customization.c11n_items.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "filter(function or None, iterable) -> list, string or tuple\n\nReturn a sequence yielding those items of iterable for which function(item)\nis true. If function is None, return the items that are true.\nIf iterable is a string or a tuple, the result also has that type; otherwise\nit is always a list.", 
    "kind": "native_callable"
  }
}

### gui.shared.gui_items.customization.c11n_items.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.makeIntCompactDescrByID

- Kind: function
- Signature: (itemTypeName, nationID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "itemTypeName", 
      "nationID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.parseCompDescr

- Kind: function
- Signature: (customizationElementCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "customizationElementCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/__init__.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.parseOutfitDescr

- Kind: function
- Signature: (outfitDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "outfitDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/customizations.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.personalNumIconTemplate

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "number", 
      "width", 
      "height", 
      "texture", 
      "fontPath", 
      "textureMask", 
      "background"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.personalNumIconUrl

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "number", 
      "width", 
      "height", 
      "texture", 
      "fontPath", 
      "textureMask", 
      "background"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.previewTemplate

- Kind: function
- Signature: (texture, width, height, innerWidth, innerHeight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "texture", 
      "width", 
      "height", 
      "innerWidth", 
      "innerHeight"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.previewUrl

- Kind: function
- Signature: (texture, width, height, innerWidth, innerHeight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "texture", 
      "width", 
      "height", 
      "innerWidth", 
      "innerHeight"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.range

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "range(stop) -> list of integers\nrange(start, stop[, step]) -> list of integers\n\nReturn a list containing an arithmetic progression of integers.\nrange(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.\nWhen step is given, it specifies the increment (or decrement).\nFor example, range(4) returns [0, 1, 2, 3].  The end point is omitted!\nThese are exactly the valid indices for a list of 4 elements.", 
    "kind": "native_callable"
  }
}

### gui.shared.gui_items.customization.c11n_items.urlencode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "query", 
      "doseq"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.customization.c11n_items.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.gui_items.customization.c11n_items.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.customization.c11n_items.Area — INHERITS → vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Attachment.getIconApplied (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Attachment.hasSlot (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Attachment.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Attachment.applyType (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Attachment.attachmentLogic (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Attachment.crashModelName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Attachment.hangarModelName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Attachment.leftModelName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Attachment.modelName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Attachment.previewTexture (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Attachment.rightModelName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Attachment.rotatable (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Attachment.scalable (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Attachment.scaleFactorId (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Attachment.sequenceId (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Attachment.size (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Attachment.texture (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Camouflage — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Camouflage.getIconApplied (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Camouflage — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Camouflage.getSpecialArgs (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Camouflage.icon (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Camouflage.iconUrl (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Camouflage.imageOptions (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Camouflage.isFullRGB (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Camouflage.palettes (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Camouflage.rotation (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Camouflage.scales (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Camouflage.tiling (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Camouflage.tilingSettings (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.getFormattedValue (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.getValue (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.description (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.icon (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.iconBig (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.userName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization._compare (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization._getQuestsForToken (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization._matchVehicleTags (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.availableForPurchaseProgressive (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.boundInventoryCount (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.customizationDisplayType (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.fullCount (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.fullInventoryCount (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getBoundVehicles (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getCurrentProgressOnCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getCurrentProgressionDataForVehicle (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getIconApplied (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getLatestOpenedProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getMaxProgressOnCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getMaxProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getNoveltyCounter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getQuestsProgressionInfo (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getSpecialArgs (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getTextureByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getUnlockingQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.getUsedProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.iconByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.iconResourceByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.iconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.installedCount (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.isAllSeason (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.isDesert (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.isDim (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.isEvent (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.isHiddenInUI (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.isNew (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.isQuestInProgress (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.isRare (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.isSummer (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.isUnlockedByToken (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.isUnlockingExpired (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.isWide (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.isWinter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Customization.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.bonus (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.buyCount (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.groupID (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.groupUserName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.hasBattleEffect (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.icon (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.iconUrl (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.id (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.isLimited (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.isProgressionAutoBound (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.isProgressionRewindEnabled (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.isProgressive (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.isQuestsProgression (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.isStyleOnly (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.isVehicleBound (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.itemFullTypeName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.mayApply (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.priceGroup (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.priceGroupTags (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.progressionConditions (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.rarity (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.requiredToken (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.season (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.seasons (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.showDisabled (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.specialEventIcon (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.specialEventName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.specialEventTag (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.tags (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.texture (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.userType (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Customization.userTypeID (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Decal — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Decal.canBeMirrored (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Decal — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.EDITING_STYLE_REASONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.EditingStyleReason — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Emblem — INHERITS → gui.shared.gui_items.customization.c11n_items.Decal (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem._compare (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem._isEnoughMoney (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem._sortByType (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getBigHighlightType (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getBuyPrice (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getParams (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getSellPrice (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.getTarget (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.mayRent (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.descriptor (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.fullyConfigured (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.icon (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.isForSale (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.isInInventory (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.isPremium (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.isRemovable (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.isRentable (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.isRented (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.isSecret (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.isUnlocked (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.level (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.longUserName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.name (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.rentInfo (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.restoreInfo (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.sellPrices (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.userName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.FittingItem.userType (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.buyItems (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.createCtx (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.fini (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCtx (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getItems (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getPaints (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getStyles (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.init (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.sellItem (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.clear (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.init (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.start (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.stop (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IEventsCache.update (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Inscription — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Inscription.isWide (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Inscription — INHERITS → gui.shared.gui_items.customization.c11n_items.Decal (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Insignia — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Insignia.alphabet (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Insignia — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Insignia.atlas (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Insignia — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Insignia.canBeMirrored (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Insignia — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ItemPrice.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ItemPrice.isDefined (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ItemPrice — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ItemPrice.defPrice (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ItemPrice — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ItemPrice.price (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.ItemTags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Modification — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Modification.isWide (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Modification — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Modification.modValue (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Modification — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Modification.effects (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Modification — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Modification.useNewWear (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Modification — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.get (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.items (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Money — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit._construct (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit._validateVehicle (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.adjust (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.clear (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.containers (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.copy (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.customizationDisplayType (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.diff (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.discard (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.getContainer (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.has (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.invalidate (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.invalidateItemsCounter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.isEmpty (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.isEqual (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.items (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.itemsFull (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.pack (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.patch (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.removePreview (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.removeStyle (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.setContainer (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.setProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.setSerialNumber (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.slots (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Outfit.slotsData (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Outfit.chassis (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Outfit.gun (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Outfit.hull (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Outfit.id (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Outfit.itemsCounter (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Outfit.misc (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Outfit.modelsSet (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Outfit.progressionLevel (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Outfit.serialNumber (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Outfit.style (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Outfit.turret (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Outfit.vehicleCD (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit — INHERITS → gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Paint — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Paint.color (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Paint — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Paint.gloss (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Paint — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Paint.metallic (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Paint — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.PersonalNumber.getIconApplied (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.PersonalNumber.isWide (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.PersonalNumber.numberIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.PersonalNumber.numberIconUrl (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.PersonalNumber.digitsCount (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.PersonalNumber.fontInfo (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.PersonalNumber.isMirrored (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.PersonalNumber.itemFullTypeName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.PersonalNumber.previewTexture (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecalFormTags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ProjectionDecal._ProjectionDecal__getPreviewIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ProjectionDecal._ProjectionDecal__getPreviewParams (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ProjectionDecal._matchVehicleTags (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ProjectionDecal.iconByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ProjectionDecal.iconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ProjectionDecal.isWide (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ProjectionDecal.previewIconByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ProjectionDecal.previewIconResByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.ProjectionDecal.previewIconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ProjectionDecal.canBeMirroredHorizontally (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ProjectionDecal.canBeMirroredOnlyVertically (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ProjectionDecal.canBeMirroredVertically (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ProjectionDecal.direction (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ProjectionDecal.formfactor (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ProjectionDecal.icon (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ProjectionDecal.iconUrl (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ProjectionDecal.previewIcon (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ProjectionDecal.previewIconRes (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.ProjectionDecal.scaleFactorId (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal — INHERITS → gui.shared.gui_items.customization.c11n_items.Decal (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getResource (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RentalInfoProvider._getLastFutureCycleRentInfo (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RentalInfoProvider._getSeasonExpiryTime (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.canRentRenewForSeason (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.getActiveSeasonRent (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.getExpiryState (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.getLastCycleRentInfo (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.getRentalPeriodInCycles (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.getTimeLeft (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider — INHERITS → gui.shared.gui_items.fitting_item.RentalInfoProvider (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.SeasonType — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Sequence — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Sequence.sequenceName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Sequence — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.SpecialEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.StatTrackerStatistic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.StatTracker — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.StatTracker.getStatValue (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.StatTracker — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.StatTracker.hasSlot (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.StatTracker — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.StatTracker.trackedStatistic (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.StatTracker — INHERITS → gui.shared.gui_items.customization.c11n_items.Attachment (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style._Style__createOutfit (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.canBeEditedForVehicle (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.getAdditionalOutfit (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.getAlteredOutfit (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.getAlternateItem (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.getDependenciesIntCDs (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.getDescription (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.getOutfit (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.getRentInfo (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.getUpgradePrice (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.iconByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.iconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.isEditedForVehicle (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.isInstallableOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.isItemInstallable (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.isProgressionPurchasable (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.isProgressionRequiredCanBeEdited (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.Style.isWide (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.alternateItems (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.changeableSlotTypes (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.is3D (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.isEditable (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.isLockedOnVehicle (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.isProgression (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.isProgressionRequired (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.isProgressive (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.isRentable (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.isRented (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.isWithSerialNumber (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.maxProgressionLevel (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.modelsSet (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.rentCount (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.serialNumber (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.userType (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — DECLARES_PROPERTY → gui.shared.gui_items.customization.c11n_items.Style.userTypeID (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getBonusName (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getElementBonusDesc (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getMapName (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSeasonName (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSeasonSelectedName (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSheetSeasonName (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSheetVehPartName (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getShortBonusName (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.customization.c11n_items — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.shared.gui_items.customization.c11n_items — IMPORTS → Math (Runtime module namespace reference)
- gui.shared.gui_items.customization.c11n_items — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.shared.gui_items.customization.c11n_items — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.customization.c11n_items — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.customization.c11n_items — IMPORTS → items.components.c11n_components (Runtime module namespace reference)
- gui.shared.gui_items.customization.c11n_items — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.customization.c11n_items — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.gui_items.customization.c11n_items — IMPORTS → os (Runtime module namespace reference)
- gui.shared.gui_items.customization.c11n_items — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:59Z | runtime_introspection | Read-only REPL inventory: 676 symbols and 638 relationships.
