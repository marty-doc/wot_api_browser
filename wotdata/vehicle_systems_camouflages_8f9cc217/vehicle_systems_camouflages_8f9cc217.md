# vehicle_systems.camouflages runtime API

- Module: vehicle_systems.camouflages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:23Z
- Symbols: 356
- Resources: 0

## Runtime symbols

### vehicle_systems.camouflages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 135, 
  "attribute_names": [
    "ANCHOR_TYPE_TO_SLOT_TYPE_MAP", 
    "AnimationSequence", 
    "ApplyArea", 
    "Area", 
    "AttachmentLogic", 
    "AttachmentParams", 
    "AttachmentSize", 
    "AttachmentType", 
    "BigWorld", 
    "C11N_MASK_REGION", 
    "CGF", 
    "CamoParams", 
    "CamouflageTilingType", 
    "Customization", 
    "CustomizationOutfit", 
    "CustomizationType", 
    "CustomizationTypeNames", 
    "DEFAULT_DECAL_CLIP_ANGLE", 
    "DEFAULT_DECAL_SCALE_FACTORS", 
    "DEFAULT_DECAL_TINT_COLOR", 
    "DEFAULT_GLOSS", 
    "DEFAULT_METALLIC", 
    "EMPTY_ITEM_ID", 
    "GUI_ITEM_TYPE", 
    "HANGER_POSTFIX", 
    "IGuiItemsFactory", 
    "IItemsCache", 
    "IS_EDITOR", 
    "ItemTags", 
    "LoadedModelAnimator", 
    "MAX_PROJECTION_DECALS_PER_AREA", 
    "Math", 
    "ModelAnimatorParams", 
    "ModificationType", 
    "Options", 
    "Outfit", 
    "ProjectionDecalDirectionTags", 
    "ProjectionDecalGenericParams", 
    "ProjectionDecalMatchingTags", 
    "ProjectionDecalPacker", 
    "RepaintParams", 
    "SLOT_DEFAULT_ALLOWED_MODEL", 
    "SLOT_TYPE_NAMES", 
    "SLOT_TYPE_TO_ANCHOR_TYPE_MAP", 
    "SeasonType", 
    "SlotData", 
    "SoftException", 
    "TankPartIndexes", 
    "TankPartNames", 
    "VehicleDescr", 
    "VehiclePartsTuple", 
    "Vehicular", 
    "_DEAD_VEH_WEIGHT_COEFF", 
    "_PROJECTION_DECAL_PREVIEW_ALPHA", 
    "_checkAndMirrorProjectionDecal", 
    "_checkSlotsOrder", 
    "_currentMapSeason", 
    "_findAndMatchProjectionDecalsSlotsByTags", 
    "_getAppliedAreas", 
    "_getMatchingTag", 
    "_logger", 
    "_matchTaggedProjectionDecalsToSlots", 
    "_mtvm_original_getAttachments", 
    "_mtvm_original_getOutfitData", 
    "absolute_import", 
    "c11n_constants", 
    "changeStyleProgression", 
    "computeTiling", 
    "createNationalEmblemComponents", 
    "createSlotMap", 
    "deepcopy", 
    "defaultdict", 
    "dependency", 
    "division", 
    "first", 
    "getAttachmentSlotScale", 
    "getAttachments", 
    "getAttachmentsAnimators", 
    "getAttachmentsAnimatorsPrereqs", 
    "getCamo", 
    "getCamoPrereqs", 
    "getCurrentLevelForProgressiveStyle", 
    "getDirectionAndFormFactorTags", 
    "getEmissionParams", 
    "getGenericProjectionDecals", 
    "getHangerFromId", 
    "getItemByCompactDescr", 
    "getModelAnimators", 
    "getModelAnimatorsPrereqs", 
    "getNonTankMaterials", 
    "getOutfitComponent", 
    "getOutfitData", 
    "getParams", 
    "getRepaint", 
    "getStyleProgressionOutfit", 
    "isRendererPipelineDeferred", 
    "items", 
    "listvalues", 
    "logging", 
    "lru_cache", 
    "makeIntCompactDescrByID", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "newFakeModel", 
    "old_div", 
    "parseOutfitDescr", 
    "prepareBattleOutfit", 
    "prepareFashions", 
    "processLegacyTiling", 
    "processTiling", 
    "setMaterialsVisibility", 
    "typing", 
    "updateFashions", 
    "viewitems"
  ]
}

### vehicle_systems.camouflages.ApplyArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
  "attribute_names": [
    "ALL", 
    "CAMOUFLAGE_REGIONS", 
    "CAMOUFLAGE_REGIONS_VALUE", 
    "CHASSIS", 
    "CHASSIS_1", 
    "CHASSIS_2", 
    "CHASSIS_3", 
    "CHASSIS_PAINT_REGIONS", 
    "CHASSIS_REGIONS", 
    "CHASSIS_REGIONS_VALUE", 
    "DECAL_REGIONS", 
    "DECAL_REGIONS_VALUE", 
    "EMBLEM_REGIONS", 
    "EMBLEM_REGIONS_VALUE", 
    "GUN", 
    "GUN_1", 
    "GUN_2", 
    "GUN_3", 
    "GUN_CAMOUFLAGE_REGIONS", 
    "GUN_DECAL_REGIONS", 
    "GUN_EMBLEM_REGIONS", 
    "GUN_INSCRIPTION_REGIONS", 
    "GUN_INSIGNIA_REGIONS", 
    "GUN_PAINT_REGIONS", 
    "GUN_PERSONAL_NUMBER_REGIONS", 
    "GUN_REGIONS", 
    "GUN_REGIONS_VALUE", 
    "HULL", 
    "HULL_1", 
    "HULL_2", 
    "HULL_3", 
    "HULL_CAMOUFLAGE_REGIONS", 
    "HULL_DECAL_REGIONS", 
    "HULL_EMBLEM_REGIONS", 
    "HULL_INSCRIPTION_REGIONS", 
    "HULL_INSIGNIA_REGIONS", 
    "HULL_PAINT_REGIONS", 
    "HULL_PERSONAL_NUMBER_REGIONS", 
    "HULL_REGIONS", 
    "HULL_REGIONS_VALUE", 
    "INSCRIPTION_REGIONS", 
    "INSCRIPTION_REGIONS_VALUE", 
    "INSIGNIA_REGIONS", 
    "INSIGNIA_REGIONS_VALUE", 
    "MODIFICATION_REGIONS", 
    "NONE", 
    "PAINT_REGIONS", 
    "PAINT_REGIONS_VALUE", 
    "PERSONAL_NUMBER_REGIONS", 
    "PERSONAL_NUMBER_REGIONS_VALUE", 
    "RANGE", 
    "RANGE_REGIONS_VALUE", 
    "TURRET", 
    "TURRET_1", 
    "TURRET_2", 
    "TURRET_3", 
    "TURRET_CAMOUFLAGE_REGIONS", 
    "TURRET_DECAL_REGIONS", 
    "TURRET_EMBLEM_REGIONS", 
    "TURRET_INSCRIPTION_REGIONS", 
    "TURRET_INSIGNIA_REGIONS", 
    "TURRET_PAINT_REGIONS", 
    "TURRET_PERSONAL_NUMBER_REGIONS", 
    "TURRET_REGIONS", 
    "TURRET_REGIONS_VALUE", 
    "USER_PAINT_ALLOWED_REGIONS", 
    "getAppliedCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.camouflages.ApplyArea.getAppliedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.ApplyArea"
}

### vehicle_systems.camouflages.Area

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

### vehicle_systems.camouflages.AttachmentLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "FLAGS", 
    "FLAG_ANIMATION", 
    "FLAG_PART", 
    "PREFAB", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.camouflages.AttachmentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

AttachmentParams(scale, rotation, attachNode, modelName, sequenceId, attachmentLogic, hidden, enableVisTunnel, partNodeAlias, slotName, slotId, isHanger)

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attachNode", 
    "attachmentLogic", 
    "enableVisTunnel", 
    "hidden", 
    "isHanger", 
    "modelName", 
    "partNodeAlias", 
    "rotation", 
    "scale", 
    "sequenceId", 
    "slotId", 
    "slotName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.camouflages.AttachmentParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.AttachmentParams"
}

### vehicle_systems.camouflages.AttachmentParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new AttachmentParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.AttachmentParams"
}

### vehicle_systems.camouflages.AttachmentParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new AttachmentParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.AttachmentParams"
}

### vehicle_systems.camouflages.AttachmentParams.attachNode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.AttachmentParams"
}

### vehicle_systems.camouflages.AttachmentParams.attachmentLogic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.AttachmentParams"
}

### vehicle_systems.camouflages.AttachmentParams.enableVisTunnel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.AttachmentParams"
}

### vehicle_systems.camouflages.AttachmentParams.hidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.AttachmentParams"
}

### vehicle_systems.camouflages.AttachmentParams.isHanger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.AttachmentParams"
}

### vehicle_systems.camouflages.AttachmentParams.modelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.AttachmentParams"
}

### vehicle_systems.camouflages.AttachmentParams.partNodeAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.AttachmentParams"
}

### vehicle_systems.camouflages.AttachmentParams.rotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.AttachmentParams"
}

### vehicle_systems.camouflages.AttachmentParams.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.AttachmentParams"
}

### vehicle_systems.camouflages.AttachmentParams.sequenceId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.AttachmentParams"
}

### vehicle_systems.camouflages.AttachmentParams.slotId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.AttachmentParams"
}

### vehicle_systems.camouflages.AttachmentParams.slotName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.AttachmentParams"
}

### vehicle_systems.camouflages.AttachmentSize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "LARGE", 
    "MEDIUM", 
    "SMALL", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.camouflages.AttachmentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "GUN", 
    "GUN_LEFT", 
    "GUN_MANTLET", 
    "GUN_RIGHT", 
    "GUN_SLOTS", 
    "GUN_STATIC", 
    "TURRET", 
    "UNIVERSAL", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.camouflages.C11N_MASK_REGION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.camouflages.CamoParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CamoParams(mask, excludeMap, tiling, rotation, weights, c0, c1, c2, c3, gloss, metallic, useGMTexture, glossMetallicMap, emissionParams, useNMTexture, normalMap, normalStrength)

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "c0", 
    "c1", 
    "c2", 
    "c3", 
    "emissionParams", 
    "excludeMap", 
    "gloss", 
    "glossMetallicMap", 
    "mask", 
    "metallic", 
    "normalMap", 
    "normalStrength", 
    "rotation", 
    "tiling", 
    "useGMTexture", 
    "useNMTexture", 
    "weights"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.camouflages.CamoParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CamoParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CamoParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.c0

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.c1

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.c2

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.c3

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.emissionParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 13

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.excludeMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.gloss

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.glossMetallicMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 12

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.mask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.metallic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.normalMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 15

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.normalStrength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 16

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.rotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.tiling

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.useGMTexture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.useNMTexture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 14

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamoParams.weights

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CamoParams"
}

### vehicle_systems.camouflages.CamouflageTilingType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ABSOLUTE", 
    "LEGACY", 
    "NONE", 
    "RANGE", 
    "RELATIVE", 
    "RELATIVEWITHFACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.camouflages.Customization

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 94, 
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

### vehicle_systems.camouflages.Customization._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization._getQuestsForToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization._matchVehicleTags

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.availableForPurchaseProgressive

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.bonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.boundInventoryCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.buyCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.customizationDisplayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.fullCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.fullInventoryCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getBoundVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getCurrentProgressOnCurrentLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getCurrentProgressionDataForVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getIconApplied

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getInstalledVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getLatestOpenedProgressionLevel

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getMaxProgressOnCurrentLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getMaxProgressionLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getNoveltyCounter

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getProgressionLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getQuestsProgressionInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getSpecialArgs

- Kind: method
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getTextureByProgressionLevel

- Kind: method
- Signature: (baseTexture, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getUnlockingQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.getUsedProgressionLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.groupID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.groupUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.hasBattleEffect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.iconByProgressionLevel

- Kind: method
- Signature: (self, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.iconResourceByProgressionLevel

- Kind: method
- Signature: (self, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.iconUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.iconUrlByProgressionLevel

- Kind: method
- Signature: (self, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.installedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isAllSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isDesert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isDim

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isHiddenInUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isLimited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isProgressionAutoBound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isProgressionRewindEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isProgressive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isQuestInProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isQuestsProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isRare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isStyleOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isSummer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isUnlockedByToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isUnlockingExpired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isVehicleBound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.isWinter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.itemFullTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.mayApply

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.priceGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.priceGroupTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.progressionConditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.rarity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.requiredToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.season

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.seasons

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.showDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.specialEventIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.specialEventName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.specialEventTag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.texture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.Customization.userTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Customization"
}

### vehicle_systems.camouflages.CustomizationOutfit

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

### vehicle_systems.camouflages.CustomizationOutfit.applyAreaBitmaskToDict

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CustomizationOutfit"
}

### vehicle_systems.camouflages.CustomizationOutfit.applyDiff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CustomizationOutfit"
}

### vehicle_systems.camouflages.CustomizationOutfit.countComponents

- Kind: method
- Signature: (self, componentId, typeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CustomizationOutfit"
}

### vehicle_systems.camouflages.CustomizationOutfit.dismountComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CustomizationOutfit"
}

### vehicle_systems.camouflages.CustomizationOutfit.dismountUnsuitableComponents

- Kind: method
- Signature: (self, vehDescr, oldVehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CustomizationOutfit"
}

### vehicle_systems.camouflages.CustomizationOutfit.empty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.CustomizationOutfit"
}

### vehicle_systems.camouflages.CustomizationOutfit.getDiff

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CustomizationOutfit"
}

### vehicle_systems.camouflages.CustomizationOutfit.getGunInsignias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CustomizationOutfit"
}

### vehicle_systems.camouflages.CustomizationOutfit.getInvisibilityCamouflageId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CustomizationOutfit"
}

### vehicle_systems.camouflages.CustomizationOutfit.makeCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CustomizationOutfit"
}

### vehicle_systems.camouflages.CustomizationOutfit.removeComponent

- Kind: method
- Signature: (self, componentId, typeId, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CustomizationOutfit"
}

### vehicle_systems.camouflages.CustomizationOutfit.removeComponents

- Kind: method
- Signature: (self, typeIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CustomizationOutfit"
}

### vehicle_systems.camouflages.CustomizationOutfit.shrinkAreaBitmask

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CustomizationOutfit"
}

### vehicle_systems.camouflages.CustomizationOutfit.slotIdToDict

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CustomizationOutfit"
}

### vehicle_systems.camouflages.CustomizationOutfit.wipe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.CustomizationOutfit"
}

### vehicle_systems.camouflages.CustomizationType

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

### vehicle_systems.camouflages.DEFAULT_DECAL_CLIP_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicle_systems.camouflages.DEFAULT_GLOSS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicle_systems.camouflages.DEFAULT_METALLIC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicle_systems.camouflages.EMPTY_ITEM_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.camouflages.GUI_ITEM_TYPE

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

### vehicle_systems.camouflages.HANGER_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### vehicle_systems.camouflages.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.camouflages.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IGuiItemsFactory"
}

### vehicle_systems.camouflages.IItemsCache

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

### vehicle_systems.camouflages.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.IItemsCache"
}

### vehicle_systems.camouflages.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IItemsCache"
}

### vehicle_systems.camouflages.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IItemsCache"
}

### vehicle_systems.camouflages.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.IItemsCache"
}

### vehicle_systems.camouflages.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IItemsCache"
}

### vehicle_systems.camouflages.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.IItemsCache"
}

### vehicle_systems.camouflages.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.IItemsCache"
}

### vehicle_systems.camouflages.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_systems.camouflages.ItemTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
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

### vehicle_systems.camouflages.LoadedModelAnimator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

LoadedModelAnimator(animator, node, attachmentPartNode)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "animator", 
    "attachmentPartNode", 
    "node"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.camouflages.LoadedModelAnimator._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.LoadedModelAnimator"
}

### vehicle_systems.camouflages.LoadedModelAnimator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new LoadedModelAnimator object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.LoadedModelAnimator"
}

### vehicle_systems.camouflages.LoadedModelAnimator._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new LoadedModelAnimator object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.LoadedModelAnimator"
}

### vehicle_systems.camouflages.LoadedModelAnimator.animator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.LoadedModelAnimator"
}

### vehicle_systems.camouflages.LoadedModelAnimator.attachmentPartNode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.LoadedModelAnimator"
}

### vehicle_systems.camouflages.LoadedModelAnimator.node

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.LoadedModelAnimator"
}

### vehicle_systems.camouflages.MAX_PROJECTION_DECALS_PER_AREA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.camouflages.ModelAnimatorParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ModelAnimatorParams(transform, attachNode, animatorName)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "animatorName", 
    "attachNode", 
    "transform"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.camouflages.ModelAnimatorParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.ModelAnimatorParams"
}

### vehicle_systems.camouflages.ModelAnimatorParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ModelAnimatorParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.ModelAnimatorParams"
}

### vehicle_systems.camouflages.ModelAnimatorParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ModelAnimatorParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.ModelAnimatorParams"
}

### vehicle_systems.camouflages.ModelAnimatorParams.animatorName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.ModelAnimatorParams"
}

### vehicle_systems.camouflages.ModelAnimatorParams.attachNode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.ModelAnimatorParams"
}

### vehicle_systems.camouflages.ModelAnimatorParams.transform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.ModelAnimatorParams"
}

### vehicle_systems.camouflages.ModificationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CAMOUFLAGE_AGE", 
    "GLOSS", 
    "METALLIC", 
    "PAINT_AGE", 
    "PAINT_FADING", 
    "UNDEFINED", 
    "USE_NEW_WEAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.camouflages.Options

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

### vehicle_systems.camouflages.Outfit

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

### vehicle_systems.camouflages.Outfit._Outfit__getTypeRegions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit._construct

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit._validateVehicle

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.containers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.customizationDisplayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.getContainer

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.has

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.invalidateItemsCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.isEqual

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.itemsCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.itemsFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.misc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.originalCustomizationDisplayType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.patch

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.progressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.removePreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.removeStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.serialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.setContainer

- Kind: method
- Signature: (self, areaID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.setProgressionLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.setSerialNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.slots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.slotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.style

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.Outfit.vehicleCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.Outfit"
}

### vehicle_systems.camouflages.ProjectionDecalDirectionTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "ANY", 
    "FRONT", 
    "LEFT", 
    "LEFT_TO_RIGHT", 
    "PREFIX", 
    "RIGHT", 
    "RIGHT_TO_LEFT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ProjectionDecalGenericParams(tintColor, position, rotation, scale, decalMap, glossDecalMap, applyAreas, clipAngle, mirroredHorizontally, mirroredVertically, doubleSided, scaleBySlotSize, emissionParams)

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "applyAreas", 
    "clipAngle", 
    "decalMap", 
    "doubleSided", 
    "emissionParams", 
    "glossDecalMap", 
    "mirroredHorizontally", 
    "mirroredVertically", 
    "position", 
    "rotation", 
    "scale", 
    "scaleBySlotSize", 
    "tintColor"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalGenericParams"
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ProjectionDecalGenericParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalGenericParams"
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ProjectionDecalGenericParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalGenericParams"
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams.applyAreas

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalGenericParams"
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams.clipAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalGenericParams"
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams.decalMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalGenericParams"
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams.doubleSided

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalGenericParams"
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams.emissionParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 12

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalGenericParams"
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams.glossDecalMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalGenericParams"
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams.mirroredHorizontally

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalGenericParams"
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams.mirroredVertically

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalGenericParams"
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalGenericParams"
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams.rotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalGenericParams"
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalGenericParams"
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams.scaleBySlotSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalGenericParams"
}

### vehicle_systems.camouflages.ProjectionDecalGenericParams.tintColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalGenericParams"
}

### vehicle_systems.camouflages.ProjectionDecalMatchingTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "COVER", 
    "MIMIC", 
    "SAFE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.camouflages.ProjectionDecalPacker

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

### vehicle_systems.camouflages.ProjectionDecalPacker.getRawComponent

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalPacker"
}

### vehicle_systems.camouflages.ProjectionDecalPacker.invalidate

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalPacker"
}

### vehicle_systems.camouflages.ProjectionDecalPacker.pack

- Kind: method
- Signature: (slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalPacker"
}

### vehicle_systems.camouflages.ProjectionDecalPacker.removePreview

- Kind: method
- Signature: (cls, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalPacker"
}

### vehicle_systems.camouflages.ProjectionDecalPacker.unpack

- Kind: method
- Signature: (cls, slot, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.ProjectionDecalPacker"
}

### vehicle_systems.camouflages.RepaintParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PaintParams(enabled, baseColor, color, metallic, gloss, fading, strength, useNewWear)

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "baseColor", 
    "color", 
    "enabled", 
    "fading", 
    "gloss", 
    "metallic", 
    "strength", 
    "useNewWear"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.camouflages.RepaintParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.RepaintParams"
}

### vehicle_systems.camouflages.RepaintParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PaintParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.RepaintParams"
}

### vehicle_systems.camouflages.RepaintParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PaintParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.RepaintParams"
}

### vehicle_systems.camouflages.RepaintParams.baseColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.RepaintParams"
}

### vehicle_systems.camouflages.RepaintParams.color

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.RepaintParams"
}

### vehicle_systems.camouflages.RepaintParams.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.RepaintParams"
}

### vehicle_systems.camouflages.RepaintParams.fading

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.RepaintParams"
}

### vehicle_systems.camouflages.RepaintParams.gloss

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.RepaintParams"
}

### vehicle_systems.camouflages.RepaintParams.metallic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.RepaintParams"
}

### vehicle_systems.camouflages.RepaintParams.strength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.RepaintParams"
}

### vehicle_systems.camouflages.RepaintParams.useNewWear

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.RepaintParams"
}

### vehicle_systems.camouflages.SLOT_DEFAULT_ALLOWED_MODEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### vehicle_systems.camouflages.SLOT_TYPE_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ALL", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "DECALS", 
    "EDITABLE_STYLE_DELETABLE", 
    "EFFECT", 
    "EMBLEM", 
    "FIXED", 
    "FIXED_EMBLEM", 
    "FIXED_INSCRIPTION", 
    "FIXED_PROJECTION_DECAL", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "PAINT", 
    "PROJECTION_DECAL", 
    "STAT_TRACKER", 
    "STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.camouflages.SeasonType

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

### vehicle_systems.camouflages.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.SeasonType"
}

### vehicle_systems.camouflages.SlotData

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

### vehicle_systems.camouflages.SlotData.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.SlotData"
}

### vehicle_systems.camouflages.SlotData.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.SlotData"
}

### vehicle_systems.camouflages.SlotData.isEqual

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.SlotData"
}

### vehicle_systems.camouflages.SlotData.weakDiff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.SlotData"
}

### vehicle_systems.camouflages.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### vehicle_systems.camouflages.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.camouflages.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.TankPartIndexes"
}

### vehicle_systems.camouflages.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.camouflages.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.TankPartNames"
}

### vehicle_systems.camouflages.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.TankPartNames"
}

### vehicle_systems.camouflages.VehicleDescr

- Kind: function
- Signature: (compactDescr=, typeID=, typeName=, xmlPath=, extData=, forceUpdateAttrs=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.VehiclePartsTuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehiclePartsTuple(chassis, hull, turret, gun)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chassis", 
    "gun", 
    "hull", 
    "turret"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.camouflages.VehiclePartsTuple._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.VehiclePartsTuple"
}

### vehicle_systems.camouflages.VehiclePartsTuple._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehiclePartsTuple object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.VehiclePartsTuple"
}

### vehicle_systems.camouflages.VehiclePartsTuple._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehiclePartsTuple object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.camouflages.VehiclePartsTuple"
}

### vehicle_systems.camouflages.VehiclePartsTuple.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.VehiclePartsTuple"
}

### vehicle_systems.camouflages.VehiclePartsTuple.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.VehiclePartsTuple"
}

### vehicle_systems.camouflages.VehiclePartsTuple.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.VehiclePartsTuple"
}

### vehicle_systems.camouflages.VehiclePartsTuple.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.camouflages.VehiclePartsTuple"
}

### vehicle_systems.camouflages._DEAD_VEH_WEIGHT_COEFF

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicle_systems.camouflages._PROJECTION_DECAL_PREVIEW_ALPHA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicle_systems.camouflages._checkAndMirrorProjectionDecal

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages._checkSlotsOrder

- Kind: function
- Signature: (slots, appliedDecals)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages._currentMapSeason

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages._findAndMatchProjectionDecalsSlotsByTags

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages._getAppliedAreas

- Kind: function
- Signature: (mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages._getMatchingTag

- Kind: function
- Signature: (slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### vehicle_systems.camouflages._matchTaggedProjectionDecalsToSlots

- Kind: function
- Signature: (projectionDecalsMultiSlot, slotsByTagMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages._mtvm_original_getAttachments

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages._mtvm_original_getOutfitData

- Kind: function
- Signature: (appearance, outfit, vehicleDescr, isDamaged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.changeStyleProgression

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.computeTiling

- Kind: function
- Signature: (tilingSettings, textureSize, aoTextureSize, vehDensity, vehPartDensity, vehLength, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.createNationalEmblemComponents

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.createSlotMap

- Kind: function
- Signature: (vehDescr, slotTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### vehicle_systems.camouflages.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getAttachmentSlotScale

- Kind: function
- Signature: (applyType, baseSize, selectedSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getAttachments

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getAttachmentsAnimators

- Kind: function
- Signature: (attachments, spaceId, loadedAnimators, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getAttachmentsAnimatorsPrereqs

- Kind: function
- Signature: (attachments, spaceId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getCamo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getCamoPrereqs

- Kind: function
- Signature: (outfit, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getCurrentLevelForProgressiveStyle

- Kind: function
- Signature: (outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getDirectionAndFormFactorTags

- Kind: function
- Signature: (slotParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getEmissionParams

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getGenericProjectionDecals

- Kind: function
- Signature: (outfit, vehDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getHangerFromId

- Kind: function
- Signature: (id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getItemByCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getModelAnimators

- Kind: function
- Signature: (outfit, vehicleDescr, spaceId, loadedAnimators, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getModelAnimatorsPrereqs

- Kind: function
- Signature: (outfit, spaceId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getNonTankMaterials

- Kind: function
- Signature: (outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getOutfitComponent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getOutfitData

- Kind: function
- Signature: (appearance, outfit, vehicleDescr, isDamaged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getParams

- Kind: function
- Signature: (outfit, vehicleDescr, slotTypeName, slotType, paramsConverter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getRepaint

- Kind: function
- Signature: (outfit, containerId, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.getStyleProgressionOutfit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.isRendererPipelineDeferred

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.lru_cache

- Kind: function
- Signature: (maxsize=100, typed=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.makeIntCompactDescrByID

- Kind: function
- Signature: (itemTypeName, nationID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.newFakeModel

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.parseOutfitDescr

- Kind: function
- Signature: (outfitDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.prepareBattleOutfit

- Kind: function
- Signature: (outfitCD, vehicleDescriptor, vehicleId, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.prepareFashions

- Kind: function
- Signature: (isDamaged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.processLegacyTiling

- Kind: function
- Signature: (vDesc, descId, camouflage, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.processTiling

- Kind: function
- Signature: (appearance, vDesc, descId, camouflage, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.setMaterialsVisibility

- Kind: function
- Signature: (appearance, materials, visibility)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.updateFashions

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.camouflages.viewitems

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

- vehicle_systems.camouflages.ApplyArea — DECLARES_METHOD → vehicle_systems.camouflages.ApplyArea.getAppliedCount (Runtime class dictionary)
- vehicle_systems.camouflages.ApplyArea — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.camouflages.Area — INHERITS → vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- vehicle_systems.camouflages.AttachmentLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.camouflages.AttachmentParams — DECLARES_METHOD → vehicle_systems.camouflages.AttachmentParams._asdict (Runtime class dictionary)
- vehicle_systems.camouflages.AttachmentParams — DECLARES_METHOD → vehicle_systems.camouflages.AttachmentParams._make (Runtime class dictionary)
- vehicle_systems.camouflages.AttachmentParams — DECLARES_METHOD → vehicle_systems.camouflages.AttachmentParams._replace (Runtime class dictionary)
- vehicle_systems.camouflages.AttachmentParams — DECLARES_PROPERTY → vehicle_systems.camouflages.AttachmentParams.attachNode (Runtime property descriptor)
- vehicle_systems.camouflages.AttachmentParams — DECLARES_PROPERTY → vehicle_systems.camouflages.AttachmentParams.attachmentLogic (Runtime property descriptor)
- vehicle_systems.camouflages.AttachmentParams — DECLARES_PROPERTY → vehicle_systems.camouflages.AttachmentParams.enableVisTunnel (Runtime property descriptor)
- vehicle_systems.camouflages.AttachmentParams — DECLARES_PROPERTY → vehicle_systems.camouflages.AttachmentParams.hidden (Runtime property descriptor)
- vehicle_systems.camouflages.AttachmentParams — DECLARES_PROPERTY → vehicle_systems.camouflages.AttachmentParams.isHanger (Runtime property descriptor)
- vehicle_systems.camouflages.AttachmentParams — DECLARES_PROPERTY → vehicle_systems.camouflages.AttachmentParams.modelName (Runtime property descriptor)
- vehicle_systems.camouflages.AttachmentParams — DECLARES_PROPERTY → vehicle_systems.camouflages.AttachmentParams.partNodeAlias (Runtime property descriptor)
- vehicle_systems.camouflages.AttachmentParams — DECLARES_PROPERTY → vehicle_systems.camouflages.AttachmentParams.rotation (Runtime property descriptor)
- vehicle_systems.camouflages.AttachmentParams — DECLARES_PROPERTY → vehicle_systems.camouflages.AttachmentParams.scale (Runtime property descriptor)
- vehicle_systems.camouflages.AttachmentParams — DECLARES_PROPERTY → vehicle_systems.camouflages.AttachmentParams.sequenceId (Runtime property descriptor)
- vehicle_systems.camouflages.AttachmentParams — DECLARES_PROPERTY → vehicle_systems.camouflages.AttachmentParams.slotId (Runtime property descriptor)
- vehicle_systems.camouflages.AttachmentParams — DECLARES_PROPERTY → vehicle_systems.camouflages.AttachmentParams.slotName (Runtime property descriptor)
- vehicle_systems.camouflages.AttachmentParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.camouflages.AttachmentSize — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.camouflages.AttachmentType — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.camouflages.CamoParams — DECLARES_METHOD → vehicle_systems.camouflages.CamoParams._asdict (Runtime class dictionary)
- vehicle_systems.camouflages.CamoParams — DECLARES_METHOD → vehicle_systems.camouflages.CamoParams._make (Runtime class dictionary)
- vehicle_systems.camouflages.CamoParams — DECLARES_METHOD → vehicle_systems.camouflages.CamoParams._replace (Runtime class dictionary)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.c0 (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.c1 (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.c2 (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.c3 (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.emissionParams (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.excludeMap (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.gloss (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.glossMetallicMap (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.mask (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.metallic (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.normalMap (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.normalStrength (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.rotation (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.tiling (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.useGMTexture (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.useNMTexture (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — DECLARES_PROPERTY → vehicle_systems.camouflages.CamoParams.weights (Runtime property descriptor)
- vehicle_systems.camouflages.CamoParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.camouflages.CamouflageTilingType — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.camouflages.CustomizationOutfit — DECLARES_METHOD → vehicle_systems.camouflages.CustomizationOutfit.applyAreaBitmaskToDict (Runtime class dictionary)
- vehicle_systems.camouflages.CustomizationOutfit — DECLARES_METHOD → vehicle_systems.camouflages.CustomizationOutfit.applyDiff (Runtime class dictionary)
- vehicle_systems.camouflages.CustomizationOutfit — DECLARES_METHOD → vehicle_systems.camouflages.CustomizationOutfit.countComponents (Runtime class dictionary)
- vehicle_systems.camouflages.CustomizationOutfit — DECLARES_METHOD → vehicle_systems.camouflages.CustomizationOutfit.dismountComponents (Runtime class dictionary)
- vehicle_systems.camouflages.CustomizationOutfit — DECLARES_METHOD → vehicle_systems.camouflages.CustomizationOutfit.dismountUnsuitableComponents (Runtime class dictionary)
- vehicle_systems.camouflages.CustomizationOutfit — DECLARES_METHOD → vehicle_systems.camouflages.CustomizationOutfit.getDiff (Runtime class dictionary)
- vehicle_systems.camouflages.CustomizationOutfit — DECLARES_METHOD → vehicle_systems.camouflages.CustomizationOutfit.getGunInsignias (Runtime class dictionary)
- vehicle_systems.camouflages.CustomizationOutfit — DECLARES_METHOD → vehicle_systems.camouflages.CustomizationOutfit.getInvisibilityCamouflageId (Runtime class dictionary)
- vehicle_systems.camouflages.CustomizationOutfit — DECLARES_METHOD → vehicle_systems.camouflages.CustomizationOutfit.makeCompDescr (Runtime class dictionary)
- vehicle_systems.camouflages.CustomizationOutfit — DECLARES_METHOD → vehicle_systems.camouflages.CustomizationOutfit.removeComponent (Runtime class dictionary)
- vehicle_systems.camouflages.CustomizationOutfit — DECLARES_METHOD → vehicle_systems.camouflages.CustomizationOutfit.removeComponents (Runtime class dictionary)
- vehicle_systems.camouflages.CustomizationOutfit — DECLARES_METHOD → vehicle_systems.camouflages.CustomizationOutfit.shrinkAreaBitmask (Runtime class dictionary)
- vehicle_systems.camouflages.CustomizationOutfit — DECLARES_METHOD → vehicle_systems.camouflages.CustomizationOutfit.slotIdToDict (Runtime class dictionary)
- vehicle_systems.camouflages.CustomizationOutfit — DECLARES_METHOD → vehicle_systems.camouflages.CustomizationOutfit.wipe (Runtime class dictionary)
- vehicle_systems.camouflages.CustomizationOutfit — DECLARES_PROPERTY → vehicle_systems.camouflages.CustomizationOutfit.empty (Runtime property descriptor)
- vehicle_systems.camouflages.CustomizationOutfit — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_systems.camouflages.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization._compare (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization._getQuestsForToken (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization._matchVehicleTags (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.availableForPurchaseProgressive (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.boundInventoryCount (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.customizationDisplayType (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.fullCount (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.fullInventoryCount (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getBonusIcon (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getBoundVehicles (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getCurrentProgressOnCurrentLevel (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getCurrentProgressionDataForVehicle (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getGUIEmblemID (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getIconApplied (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getInstalledVehicles (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getLatestOpenedProgressionLevel (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getMaxProgressOnCurrentLevel (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getMaxProgressionLevel (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getNoveltyCounter (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getProgressionLevel (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getQuestsProgressionInfo (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getSpecialArgs (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getTextureByProgressionLevel (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getUnlockingQuests (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.getUsedProgressionLevel (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.iconByProgressionLevel (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.iconResourceByProgressionLevel (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.iconUrlByProgressionLevel (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.installedCount (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.isAllSeason (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.isDesert (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.isDim (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.isEvent (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.isHiddenInUI (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.isNew (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.isQuestInProgress (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.isRare (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.isSummer (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.isUnlockedByToken (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.isUnlockingExpired (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.isWide (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.isWinter (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_METHOD → vehicle_systems.camouflages.Customization.mayInstall (Runtime class dictionary)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.bonus (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.buyCount (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.groupID (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.groupUserName (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.hasBattleEffect (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.icon (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.iconUrl (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.id (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.inventoryCount (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.isLimited (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.isProgressionAutoBound (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.isProgressionRewindEnabled (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.isProgressive (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.isQuestsProgression (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.isStyleOnly (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.isVehicleBound (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.itemFullTypeName (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.itemTypeName (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.mayApply (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.priceGroup (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.priceGroupTags (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.progressionConditions (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.rarity (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.requiredToken (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.season (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.seasons (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.showDisabled (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.specialEventIcon (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.specialEventName (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.specialEventTag (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.tags (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.texture (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.userType (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — DECLARES_PROPERTY → vehicle_systems.camouflages.Customization.userTypeID (Runtime property descriptor)
- vehicle_systems.camouflages.Customization — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- vehicle_systems.camouflages.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.clear (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createBadge (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createShell (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createTankman (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — DECLARES_METHOD → vehicle_systems.camouflages.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- vehicle_systems.camouflages.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.camouflages.IItemsCache — DECLARES_METHOD → vehicle_systems.camouflages.IItemsCache.fini (Runtime class dictionary)
- vehicle_systems.camouflages.IItemsCache — DECLARES_METHOD → vehicle_systems.camouflages.IItemsCache.init (Runtime class dictionary)
- vehicle_systems.camouflages.IItemsCache — DECLARES_METHOD → vehicle_systems.camouflages.IItemsCache.onDisconnected (Runtime class dictionary)
- vehicle_systems.camouflages.IItemsCache — DECLARES_METHOD → vehicle_systems.camouflages.IItemsCache.update (Runtime class dictionary)
- vehicle_systems.camouflages.IItemsCache — DECLARES_PROPERTY → vehicle_systems.camouflages.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- vehicle_systems.camouflages.IItemsCache — DECLARES_PROPERTY → vehicle_systems.camouflages.IItemsCache.items (Runtime property descriptor)
- vehicle_systems.camouflages.IItemsCache — DECLARES_PROPERTY → vehicle_systems.camouflages.IItemsCache.waitForSync (Runtime property descriptor)
- vehicle_systems.camouflages.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- vehicle_systems.camouflages.ItemTags — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.camouflages.LoadedModelAnimator — DECLARES_METHOD → vehicle_systems.camouflages.LoadedModelAnimator._asdict (Runtime class dictionary)
- vehicle_systems.camouflages.LoadedModelAnimator — DECLARES_METHOD → vehicle_systems.camouflages.LoadedModelAnimator._make (Runtime class dictionary)
- vehicle_systems.camouflages.LoadedModelAnimator — DECLARES_METHOD → vehicle_systems.camouflages.LoadedModelAnimator._replace (Runtime class dictionary)
- vehicle_systems.camouflages.LoadedModelAnimator — DECLARES_PROPERTY → vehicle_systems.camouflages.LoadedModelAnimator.animator (Runtime property descriptor)
- vehicle_systems.camouflages.LoadedModelAnimator — DECLARES_PROPERTY → vehicle_systems.camouflages.LoadedModelAnimator.attachmentPartNode (Runtime property descriptor)
- vehicle_systems.camouflages.LoadedModelAnimator — DECLARES_PROPERTY → vehicle_systems.camouflages.LoadedModelAnimator.node (Runtime property descriptor)
- vehicle_systems.camouflages.LoadedModelAnimator — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.camouflages.ModelAnimatorParams — DECLARES_METHOD → vehicle_systems.camouflages.ModelAnimatorParams._asdict (Runtime class dictionary)
- vehicle_systems.camouflages.ModelAnimatorParams — DECLARES_METHOD → vehicle_systems.camouflages.ModelAnimatorParams._make (Runtime class dictionary)
- vehicle_systems.camouflages.ModelAnimatorParams — DECLARES_METHOD → vehicle_systems.camouflages.ModelAnimatorParams._replace (Runtime class dictionary)
- vehicle_systems.camouflages.ModelAnimatorParams — DECLARES_PROPERTY → vehicle_systems.camouflages.ModelAnimatorParams.animatorName (Runtime property descriptor)
- vehicle_systems.camouflages.ModelAnimatorParams — DECLARES_PROPERTY → vehicle_systems.camouflages.ModelAnimatorParams.attachNode (Runtime property descriptor)
- vehicle_systems.camouflages.ModelAnimatorParams — DECLARES_PROPERTY → vehicle_systems.camouflages.ModelAnimatorParams.transform (Runtime property descriptor)
- vehicle_systems.camouflages.ModelAnimatorParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.camouflages.ModificationType — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit._construct (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit._validateVehicle (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.adjust (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.clear (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.containers (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.copy (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.customizationDisplayType (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.diff (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.discard (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.getContainer (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.has (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.invalidate (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.invalidateItemsCounter (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.isEmpty (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.isEqual (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.items (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.itemsFull (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.pack (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.patch (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.removePreview (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.removeStyle (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.setContainer (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.setProgressionLevel (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.setSerialNumber (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.slots (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_METHOD → vehicle_systems.camouflages.Outfit.slotsData (Runtime class dictionary)
- vehicle_systems.camouflages.Outfit — DECLARES_PROPERTY → vehicle_systems.camouflages.Outfit.chassis (Runtime property descriptor)
- vehicle_systems.camouflages.Outfit — DECLARES_PROPERTY → vehicle_systems.camouflages.Outfit.gun (Runtime property descriptor)
- vehicle_systems.camouflages.Outfit — DECLARES_PROPERTY → vehicle_systems.camouflages.Outfit.hull (Runtime property descriptor)
- vehicle_systems.camouflages.Outfit — DECLARES_PROPERTY → vehicle_systems.camouflages.Outfit.id (Runtime property descriptor)
- vehicle_systems.camouflages.Outfit — DECLARES_PROPERTY → vehicle_systems.camouflages.Outfit.itemsCounter (Runtime property descriptor)
- vehicle_systems.camouflages.Outfit — DECLARES_PROPERTY → vehicle_systems.camouflages.Outfit.misc (Runtime property descriptor)
- vehicle_systems.camouflages.Outfit — DECLARES_PROPERTY → vehicle_systems.camouflages.Outfit.modelsSet (Runtime property descriptor)
- vehicle_systems.camouflages.Outfit — DECLARES_PROPERTY → vehicle_systems.camouflages.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- vehicle_systems.camouflages.Outfit — DECLARES_PROPERTY → vehicle_systems.camouflages.Outfit.progressionLevel (Runtime property descriptor)
- vehicle_systems.camouflages.Outfit — DECLARES_PROPERTY → vehicle_systems.camouflages.Outfit.serialNumber (Runtime property descriptor)
- vehicle_systems.camouflages.Outfit — DECLARES_PROPERTY → vehicle_systems.camouflages.Outfit.style (Runtime property descriptor)
- vehicle_systems.camouflages.Outfit — DECLARES_PROPERTY → vehicle_systems.camouflages.Outfit.turret (Runtime property descriptor)
- vehicle_systems.camouflages.Outfit — DECLARES_PROPERTY → vehicle_systems.camouflages.Outfit.vehicleCD (Runtime property descriptor)
- vehicle_systems.camouflages.Outfit — INHERITS → gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- vehicle_systems.camouflages.ProjectionDecalDirectionTags — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — DECLARES_METHOD → vehicle_systems.camouflages.ProjectionDecalGenericParams._asdict (Runtime class dictionary)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — DECLARES_METHOD → vehicle_systems.camouflages.ProjectionDecalGenericParams._make (Runtime class dictionary)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — DECLARES_METHOD → vehicle_systems.camouflages.ProjectionDecalGenericParams._replace (Runtime class dictionary)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — DECLARES_PROPERTY → vehicle_systems.camouflages.ProjectionDecalGenericParams.applyAreas (Runtime property descriptor)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — DECLARES_PROPERTY → vehicle_systems.camouflages.ProjectionDecalGenericParams.clipAngle (Runtime property descriptor)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — DECLARES_PROPERTY → vehicle_systems.camouflages.ProjectionDecalGenericParams.decalMap (Runtime property descriptor)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — DECLARES_PROPERTY → vehicle_systems.camouflages.ProjectionDecalGenericParams.doubleSided (Runtime property descriptor)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — DECLARES_PROPERTY → vehicle_systems.camouflages.ProjectionDecalGenericParams.emissionParams (Runtime property descriptor)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — DECLARES_PROPERTY → vehicle_systems.camouflages.ProjectionDecalGenericParams.glossDecalMap (Runtime property descriptor)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — DECLARES_PROPERTY → vehicle_systems.camouflages.ProjectionDecalGenericParams.mirroredHorizontally (Runtime property descriptor)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — DECLARES_PROPERTY → vehicle_systems.camouflages.ProjectionDecalGenericParams.mirroredVertically (Runtime property descriptor)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — DECLARES_PROPERTY → vehicle_systems.camouflages.ProjectionDecalGenericParams.position (Runtime property descriptor)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — DECLARES_PROPERTY → vehicle_systems.camouflages.ProjectionDecalGenericParams.rotation (Runtime property descriptor)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — DECLARES_PROPERTY → vehicle_systems.camouflages.ProjectionDecalGenericParams.scale (Runtime property descriptor)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — DECLARES_PROPERTY → vehicle_systems.camouflages.ProjectionDecalGenericParams.scaleBySlotSize (Runtime property descriptor)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — DECLARES_PROPERTY → vehicle_systems.camouflages.ProjectionDecalGenericParams.tintColor (Runtime property descriptor)
- vehicle_systems.camouflages.ProjectionDecalGenericParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.camouflages.ProjectionDecalMatchingTags — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.camouflages.ProjectionDecalPacker — DECLARES_METHOD → vehicle_systems.camouflages.ProjectionDecalPacker.getRawComponent (Runtime class dictionary)
- vehicle_systems.camouflages.ProjectionDecalPacker — DECLARES_METHOD → vehicle_systems.camouflages.ProjectionDecalPacker.invalidate (Runtime class dictionary)
- vehicle_systems.camouflages.ProjectionDecalPacker — DECLARES_METHOD → vehicle_systems.camouflages.ProjectionDecalPacker.pack (Runtime class dictionary)
- vehicle_systems.camouflages.ProjectionDecalPacker — DECLARES_METHOD → vehicle_systems.camouflages.ProjectionDecalPacker.removePreview (Runtime class dictionary)
- vehicle_systems.camouflages.ProjectionDecalPacker — DECLARES_METHOD → vehicle_systems.camouflages.ProjectionDecalPacker.unpack (Runtime class dictionary)
- vehicle_systems.camouflages.ProjectionDecalPacker — INHERITS → vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_systems.camouflages.RepaintParams — DECLARES_METHOD → vehicle_systems.camouflages.RepaintParams._asdict (Runtime class dictionary)
- vehicle_systems.camouflages.RepaintParams — DECLARES_METHOD → vehicle_systems.camouflages.RepaintParams._make (Runtime class dictionary)
- vehicle_systems.camouflages.RepaintParams — DECLARES_METHOD → vehicle_systems.camouflages.RepaintParams._replace (Runtime class dictionary)
- vehicle_systems.camouflages.RepaintParams — DECLARES_PROPERTY → vehicle_systems.camouflages.RepaintParams.baseColor (Runtime property descriptor)
- vehicle_systems.camouflages.RepaintParams — DECLARES_PROPERTY → vehicle_systems.camouflages.RepaintParams.color (Runtime property descriptor)
- vehicle_systems.camouflages.RepaintParams — DECLARES_PROPERTY → vehicle_systems.camouflages.RepaintParams.enabled (Runtime property descriptor)
- vehicle_systems.camouflages.RepaintParams — DECLARES_PROPERTY → vehicle_systems.camouflages.RepaintParams.fading (Runtime property descriptor)
- vehicle_systems.camouflages.RepaintParams — DECLARES_PROPERTY → vehicle_systems.camouflages.RepaintParams.gloss (Runtime property descriptor)
- vehicle_systems.camouflages.RepaintParams — DECLARES_PROPERTY → vehicle_systems.camouflages.RepaintParams.metallic (Runtime property descriptor)
- vehicle_systems.camouflages.RepaintParams — DECLARES_PROPERTY → vehicle_systems.camouflages.RepaintParams.strength (Runtime property descriptor)
- vehicle_systems.camouflages.RepaintParams — DECLARES_PROPERTY → vehicle_systems.camouflages.RepaintParams.useNewWear (Runtime property descriptor)
- vehicle_systems.camouflages.RepaintParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.camouflages.SLOT_TYPE_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.camouflages.SeasonType — DECLARES_METHOD → vehicle_systems.camouflages.SeasonType.fromArenaKind (Runtime class dictionary)
- vehicle_systems.camouflages.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.camouflages.SlotData — DECLARES_METHOD → vehicle_systems.camouflages.SlotData.diff (Runtime class dictionary)
- vehicle_systems.camouflages.SlotData — DECLARES_METHOD → vehicle_systems.camouflages.SlotData.isEmpty (Runtime class dictionary)
- vehicle_systems.camouflages.SlotData — DECLARES_METHOD → vehicle_systems.camouflages.SlotData.isEqual (Runtime class dictionary)
- vehicle_systems.camouflages.SlotData — DECLARES_METHOD → vehicle_systems.camouflages.SlotData.weakDiff (Runtime class dictionary)
- vehicle_systems.camouflages.SlotData — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.camouflages.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- vehicle_systems.camouflages.TankPartIndexes — DECLARES_METHOD → vehicle_systems.camouflages.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_systems.camouflages.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.camouflages.TankPartNames — DECLARES_METHOD → vehicle_systems.camouflages.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_systems.camouflages.TankPartNames — DECLARES_METHOD → vehicle_systems.camouflages.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.camouflages.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.camouflages.VehiclePartsTuple — DECLARES_METHOD → vehicle_systems.camouflages.VehiclePartsTuple._asdict (Runtime class dictionary)
- vehicle_systems.camouflages.VehiclePartsTuple — DECLARES_METHOD → vehicle_systems.camouflages.VehiclePartsTuple._make (Runtime class dictionary)
- vehicle_systems.camouflages.VehiclePartsTuple — DECLARES_METHOD → vehicle_systems.camouflages.VehiclePartsTuple._replace (Runtime class dictionary)
- vehicle_systems.camouflages.VehiclePartsTuple — DECLARES_PROPERTY → vehicle_systems.camouflages.VehiclePartsTuple.chassis (Runtime property descriptor)
- vehicle_systems.camouflages.VehiclePartsTuple — DECLARES_PROPERTY → vehicle_systems.camouflages.VehiclePartsTuple.gun (Runtime property descriptor)
- vehicle_systems.camouflages.VehiclePartsTuple — DECLARES_PROPERTY → vehicle_systems.camouflages.VehiclePartsTuple.hull (Runtime property descriptor)
- vehicle_systems.camouflages.VehiclePartsTuple — DECLARES_PROPERTY → vehicle_systems.camouflages.VehiclePartsTuple.turret (Runtime property descriptor)
- vehicle_systems.camouflages.VehiclePartsTuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.camouflages.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- vehicle_systems.camouflages — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.camouflages — IMPORTS → AnimationSequence (Runtime module namespace reference)
- vehicle_systems.camouflages — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.camouflages — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.camouflages — IMPORTS → Math (Runtime module namespace reference)
- vehicle_systems.camouflages — IMPORTS → Vehicular (Runtime module namespace reference)
- vehicle_systems.camouflages — IMPORTS → helpers.dependency (Runtime module namespace reference)
- vehicle_systems.camouflages — IMPORTS → items (Runtime module namespace reference)
- vehicle_systems.camouflages — IMPORTS → items.components.c11n_constants (Runtime module namespace reference)
- vehicle_systems.camouflages — IMPORTS → logging (Runtime module namespace reference)
- vehicle_systems.camouflages — IMPORTS → math (Runtime module namespace reference)
- vehicle_systems.camouflages — IMPORTS → math_utils (Runtime module namespace reference)
- vehicle_systems.camouflages — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:23Z | runtime_introspection | Read-only REPL inventory: 356 symbols and 304 relationships.
