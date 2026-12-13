# gui.Scaleform.daapi.view.lobby.customization.shared runtime API

- Module: gui.Scaleform.daapi.view.lobby.customization.shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:55Z
- Symbols: 470
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.customization.shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 142, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "AdditionalPurchaseGroups", 
    "Area", 
    "BigWorld", 
    "BillPopoverButtons", 
    "C11N_ITEM_TYPE_MAP", 
    "C11nId", 
    "COMMON_C11N_AUTO_INSTALL_TYPES", 
    "CameraMovementStates", 
    "Counter", 
    "CustomizationModes", 
    "CustomizationOutfit", 
    "CustomizationSlotUpdateVO", 
    "CustomizationTabs", 
    "CustomizationType", 
    "EDITABLE_STYLE_APPLY_TO_ALL_AREAS_TYPES", 
    "EDITABLE_STYLE_IRREMOVABLE_TYPES", 
    "EMPTY_ITEM_ID", 
    "EMPTY_PERSONAL_NUMBER", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS_ORDER_INDICES", 
    "ICustomizationService", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "ITEM_TYPE_TO_SLOT_TYPE", 
    "ITEM_TYPE_TO_TAB", 
    "ItemPrice", 
    "Math", 
    "Money", 
    "Outfit", 
    "OutfitInfo", 
    "ProjectionDecalComponent", 
    "ProjectionDecalFormTags", 
    "ProjectionDecalPacker", 
    "PurchaseItem", 
    "QUANTITY_LIMITED_CUSTOMIZATION_TYPES", 
    "R", 
    "REGIONS_SLOTS", 
    "RES_ICONS", 
    "SCALE_SIZE", 
    "SEASON_TYPE_TO_INFOTYPE_MAP", 
    "SLOT_DEFAULT_ALLOWED_MODEL", 
    "SeasonType", 
    "SlotData", 
    "TYPES_ORDER", 
    "VEHICLE_CLASS_TAGS", 
    "VEHICLE_CUSTOMIZATION", 
    "VEHICLE_TAGS", 
    "VEHICLE_TYPES_ORDER", 
    "_logger", 
    "_ms", 
    "absolute_import", 
    "addPartsToOutfit", 
    "appliedToFromSlotsIds", 
    "backport", 
    "changePartsOutfit", 
    "checkSlotsFilling", 
    "code2str", 
    "correctSlot", 
    "customizationSlotIdToUid", 
    "dependency", 
    "first", 
    "fitOutfit", 
    "fitPersonalNumber", 
    "formatPersonalNumber", 
    "fromHangarVehicleToWorldCoords", 
    "fromWorldCoordsToHangarVehicle", 
    "g_currentVehicle", 
    "getAvailableRegions", 
    "getAvailableSlots", 
    "getCommonPurchaseItems", 
    "getComponentFromSlot", 
    "getCurrentVehicleAvailableRegionsMap", 
    "getCustomPurchaseItems", 
    "getEditableStyleOutfitDiff", 
    "getEditableStyleOutfitDiffComponent", 
    "getEmptyRegions", 
    "getItemAppliedCount", 
    "getItemByCompactDescr", 
    "getItemFromSlot", 
    "getItemInstalledCount", 
    "getItemInventoryCount", 
    "getItemSlotType", 
    "getItemTypesAvailableForVehicle", 
    "getMultiSlot", 
    "getNationsFilterAssetPath", 
    "getOutfitWithoutItems", 
    "getOutfitWithoutItemsNoDiff", 
    "getProgressionItemStatusText", 
    "getProjectionSlotFormfactor", 
    "getPurchaseLimit", 
    "getSlotDataFromSlot", 
    "getStylePurchaseItems", 
    "getStyledModeRequestData", 
    "getSuitableText", 
    "getUnsuitableDependentData", 
    "icons", 
    "int2roman", 
    "isC11nEnabled", 
    "isCodeValid", 
    "isItemLimitReached", 
    "isItemUsedUp", 
    "isItemsQuantityLimitReached", 
    "isPurchaseItemLocked", 
    "isSlotFilled", 
    "isSlotLocked", 
    "isStatTrackerTabEnabled", 
    "isStyleEditedForCurrentVehicle", 
    "logging", 
    "makeVehiclesShortNamesString", 
    "namedtuple", 
    "nations", 
    "parseIntCompactDescr", 
    "remove3DStyleIncompatibleCommonItems", 
    "removeItemFromEditableStyle", 
    "removeItemsFromOutfit", 
    "removePartsFromOutfit", 
    "removeUncommonItems", 
    "removeUnselectedItemsFromEditableStyle", 
    "resetC11nItemsNovelty", 
    "struct", 
    "text_styles", 
    "typing", 
    "vehicleHasSlot", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.AdditionalPurchaseGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STYLES_GROUP_ID", 
    "UNASSIGNED_GROUP_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Area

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

### gui.Scaleform.daapi.view.lobby.customization.shared.BillPopoverButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CUSTOMIZATION_CLEAR", 
    "CUSTOMIZATION_CLEAR_LOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.C11nId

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

### gui.Scaleform.daapi.view.lobby.customization.shared.C11nId._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.C11nId._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new C11nId object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.C11nId._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new C11nId object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.C11nId.areaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.C11nId.regionIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.C11nId.slotType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CameraMovementStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Counter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "copy", 
    "elements", 
    "fromkeys", 
    "most_common", 
    "subtract", 
    "update"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Counter.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Counter"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Counter.elements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Counter"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Counter.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Counter"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Counter.most_common

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Counter"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Counter.subtract

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Counter"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Counter.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Counter"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationModes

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

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "applyAreaBitmaskToDict", 
    "applyDiff", 
    "attachments", 
    "camouflages", 
    "countComponents", 
    "customType", 
    "decals", 
    "dismountComponents", 
    "dismountUnsuitableComponents", 
    "empty", 
    "fields", 
    "getDiff", 
    "getGunInsignias", 
    "getInvisibilityCamouflageId", 
    "insignias", 
    "makeCompDescr", 
    "modifications", 
    "paints", 
    "personal_numbers", 
    "projection_decals", 
    "removeComponent", 
    "removeComponents", 
    "sequences", 
    "serial_number", 
    "shrinkAreaBitmask", 
    "slotIdToDict", 
    "stat_trackers", 
    "styleId", 
    "styleProgressionLevel", 
    "wipe"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.applyAreaBitmaskToDict

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.applyDiff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.countComponents

- Kind: method
- Signature: (self, componentId, typeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.dismountComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.dismountUnsuitableComponents

- Kind: method
- Signature: (self, vehDescr, oldVehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.empty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.getDiff

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.getGunInsignias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.getInvisibilityCamouflageId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.makeCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.removeComponent

- Kind: method
- Signature: (self, componentId, typeId, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.removeComponents

- Kind: method
- Signature: (self, typeIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.shrinkAreaBitmask

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.slotIdToDict

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.wipe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CustomizationSlotUpdateVO(slotId, itemIntCD, uid)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "itemIntCD", 
    "slotId", 
    "uid"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationSlotUpdateVO object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationSlotUpdateVO object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO.itemIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO.slotId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO.uid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationTabs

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

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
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

### gui.Scaleform.daapi.view.lobby.customization.shared.EMPTY_ITEM_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.EMPTY_PERSONAL_NUMBER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace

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

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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

### gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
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

### gui.Scaleform.daapi.view.lobby.customization.shared.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Money"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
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

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit._Outfit__getTypeRegions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit._construct

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit._validateVehicle

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.containers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.customizationDisplayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.getContainer

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.has

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.invalidateItemsCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.isEqual

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.itemsCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.itemsFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.misc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.originalCustomizationDisplayType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.patch

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.progressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.removePreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.removeStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.serialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.setContainer

- Kind: method
- Signature: (self, areaID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.setProgressionLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.setSerialNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.slots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.slotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.style

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.vehicleCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

OutfitInfo(original, modified)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "modified", 
    "original"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OutfitInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OutfitInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo.modified

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo.original

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "customType", 
    "doubleSided", 
    "fields", 
    "id", 
    "isFilled", 
    "isMirroredHorizontally", 
    "isMirroredVertically", 
    "matchingTag", 
    "options", 
    "position", 
    "preview", 
    "progressionLevel", 
    "rotation", 
    "scale", 
    "scaleFactorId", 
    "showOn", 
    "slotId", 
    "tags", 
    "tintColor"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent.isMirroredHorizontally

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent.isMirroredVertically

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent.matchingTag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalFormTags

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

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "STYLED_SLOT_ID", 
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "removePreview", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.getRawComponent

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.invalidate

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.pack

- Kind: method
- Signature: (slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.removePreview

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.unpack

- Kind: method
- Signature: (cls, slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.PurchaseItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "areaID", 
    "component", 
    "getOrderKey", 
    "group", 
    "isEdited", 
    "isFromInventory", 
    "item", 
    "locked", 
    "price", 
    "progressionLevel", 
    "regionIdx", 
    "selected", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.PurchaseItem.getOrderKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.PurchaseItem"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.SLOT_DEFAULT_ALLOWED_MODEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.SeasonType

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

### gui.Scaleform.daapi.view.lobby.customization.shared.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.SeasonType"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.SlotData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "component", 
    "diff", 
    "intCD", 
    "isEmpty", 
    "isEqual", 
    "weakDiff"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.SlotData.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.SlotData"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.SlotData.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.SlotData"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.SlotData.isEqual

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.SlotData"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.SlotData.weakDiff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.SlotData"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION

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

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getBonusName

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getElementBonusDesc

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getMapName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSeasonName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSeasonSelectedName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText

- Kind: method
- Signature: (cls, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription

- Kind: method
- Signature: (cls, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSheetSeasonName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSheetVehPartName

- Kind: method
- Signature: (cls, elementType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getShortBonusName

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared._logger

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

### gui.Scaleform.daapi.view.lobby.customization.shared._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.addPartsToOutfit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.appliedToFromSlotsIds

- Kind: function
- Signature: (slotsIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.changePartsOutfit

- Kind: function
- Signature: (season, outfit, intCD, removeIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.checkSlotsFilling

- Kind: function
- Signature: (outfit, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.code2str

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.correctSlot

- Kind: function
- Signature: (slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.customizationSlotIdToUid

- Kind: function
- Signature: (slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.fitOutfit

- Kind: function
- Signature: (outfit, availableRegionsMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.fitPersonalNumber

- Kind: function
- Signature: (number, digitsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.formatPersonalNumber

- Kind: function
- Signature: (number, digitsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.fromHangarVehicleToWorldCoords

- Kind: function
- Signature: (hangarVehicleCoords)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.fromWorldCoordsToHangarVehicle

- Kind: function
- Signature: (worldCoords)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.customization.shared.getAvailableRegions

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getAvailableSlots

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getCommonPurchaseItems

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getComponentFromSlot

- Kind: function
- Signature: (outfit, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getCurrentVehicleAvailableRegionsMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getCustomPurchaseItems

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getEditableStyleOutfitDiff

- Kind: function
- Signature: (outfit, baseOutfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getEditableStyleOutfitDiffComponent

- Kind: function
- Signature: (outfit, baseOutfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getEmptyRegions

- Kind: function
- Signature: (outfit, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getItemAppliedCount

- Kind: function
- Signature: (item, outfits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getItemByCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getItemFromSlot

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getItemInstalledCount

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getItemInventoryCount

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getItemSlotType

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getItemTypesAvailableForVehicle

- Kind: function
- Signature: (vehicle=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getMultiSlot

- Kind: function
- Signature: (outfit, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getNationsFilterAssetPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getOutfitWithoutItems

- Kind: function
- Signature: (outfitsInfo, intCD, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getOutfitWithoutItemsNoDiff

- Kind: function
- Signature: (outfits, intCD, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getProgressionItemStatusText

- Kind: function
- Signature: (level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getProjectionSlotFormfactor

- Kind: function
- Signature: (slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getPurchaseLimit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getSlotDataFromSlot

- Kind: function
- Signature: (outfit, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getStylePurchaseItems

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getStyledModeRequestData

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getSuitableText

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getUnsuitableDependentData

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isC11nEnabled

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isCodeValid

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isItemLimitReached

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isItemUsedUp

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isItemsQuantityLimitReached

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isPurchaseItemLocked

- Kind: function
- Signature: (item, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isSlotFilled

- Kind: function
- Signature: (outfit, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isSlotLocked

- Kind: function
- Signature: (outfit, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isStatTrackerTabEnabled

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isStyleEditedForCurrentVehicle

- Kind: function
- Signature: (outfits, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.makeVehiclesShortNamesString

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.remove3DStyleIncompatibleCommonItems

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.removeItemFromEditableStyle

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.removeItemsFromOutfit

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.removePartsFromOutfit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.removeUncommonItems

- Kind: function
- Signature: (outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.removeUnselectedItemsFromEditableStyle

- Kind: function
- Signature: (modifiedOutfits, baseOutfits, purchaseItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.resetC11nItemsNovelty

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.vehicleHasSlot

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.viewvalues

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

- gui.Scaleform.daapi.view.lobby.customization.shared.AdditionalPurchaseGroups — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.Area — INHERITS → vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.BillPopoverButtons — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.C11nId — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.CameraMovementStates — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.Counter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Counter.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Counter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Counter.elements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Counter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Counter.fromkeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Counter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Counter.most_common (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Counter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Counter.subtract (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Counter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Counter.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Counter — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationModes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.applyAreaBitmaskToDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.applyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.countComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.dismountComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.dismountUnsuitableComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.getDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.getGunInsignias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.getInvisibilityCamouflageId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.makeCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.removeComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.removeComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.shrinkAreaBitmask (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.slotIdToDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.wipe (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.empty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO.itemIntCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO.slotId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO.uid (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.defPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.price (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo.modified (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo.original (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit._construct (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit._validateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.adjust (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.containers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.customizationDisplayType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.diff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.discard (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.has (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.invalidateItemsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.isEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.isEqual (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.itemsFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.pack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.patch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.removePreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.removeStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.setContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.setProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.setSerialNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.slots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.slotsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.hull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.id (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.itemsCounter (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.misc (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.modelsSet (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.progressionLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.serialNumber (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.style (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.vehicleCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit — INHERITS → gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalFormTags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.getRawComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.pack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.removePreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.unpack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker — INHERITS → vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.PurchaseItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.PurchaseItem.getOrderKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.PurchaseItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.SeasonType — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.SlotData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.SlotData.diff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.SlotData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.SlotData.isEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.SlotData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.SlotData.isEqual (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.SlotData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.SlotData.weakDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.SlotData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getElementBonusDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getMapName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSeasonSelectedName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSheetSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSheetVehPartName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getShortBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.shared — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.shared — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared — IMPORTS → Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared — IMPORTS → nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared — IMPORTS → struct (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:55Z | runtime_introspection | Read-only REPL inventory: 470 symbols and 410 relationships.
